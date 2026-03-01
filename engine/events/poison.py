class Z80_engine_events_poison:
    def __init__(self):
        self.A = 0
        self.B = 0
        self.C = 0
        self.D = 0
        self.E = 0
        self.H = 0
        self.L = 0
        self.HL = 0
        self.DE = 0
        self.BC = 0
        self.memory = [0] * 65536

    def run(self):
        # LABEL: ApplyOutOfBattlePoisonDamage
        self.A = [wStatusFlags5]
        # 	ASSERT BIT_SCRIPTED_MOVEMENT_STATE == 7

        # 	add a ; overflows scripted movement state bit into carry flag

        # Jump to c, .noBlackOut  #  no black out if joypad states are being simulated
        self.A = [wPartyCount]
        self.A = self.A & self.A
        # Jump to z, .noBlackOut
        # self.IncrementDayCareMonExp()
        self.A = [wStepCounter]
        self.A = self.A & $3  #  is the counter a multiple of 4?
        # Jump to nz, .noBlackOut  #  only apply poison damage every fourth step
        # 	ld [wWhichPokemon], a

        self.HL = wPartyMon1Status
        self.DE = wPartySpecies
        # .applyDamageLoop

        self.A = [hl]
        self.A = self.A & 1 << PSN
        # Jump to z, .nextMon2  #  not poisoned
        self.HL = (self.HL - 1) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        self.A = [hld]
        self.B = self.A
        self.A = [hli]
        self.A = self.A | self.B
        # Jump to z, .nextMon  #  already fainted
        # ; subtract 1 from HP

        self.A = [hl]
        self.A = (self.A - 1) & 0xFF
        # 	ld [hld], a

        self.A = (self.A + 1) & 0xFF
        # Jump to nz, .noBorrow
        # ; borrow 1 from upper byte of HP

        # 	dec [hl]

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .nextMon
        # .noBorrow

        self.A = [hli]
        self.A = self.A | [HL]
        # Jump to nz, .nextMon  #  didn't faint from damage
        # ; the mon fainted from the damage

        # Stack operation: push hl
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], a

        self.A = [de]
        # 	ld [wPokedexNum], a

        # Stack operation: push de
        self.A = [wWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        self.A = 0
        # 	ld [wJoyIgnore], a

        # self.EnableAutoTextBoxDrawing()
        self.A = TEXT_MON_FAINTED
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # Stack operation: pop de
        # Stack operation: pop hl
        # .nextMon

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # .nextMon2

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .applyDamageLoopDone
        self.BC = wPartyMon2 - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: push hl
        self.HL = wWhichPokemon
        # 	inc [hl]

        # Stack operation: pop hl
        # Jump to .applyDamageLoop
        # .applyDamageLoopDone

        self.HL = wPartyMon1Status
        self.A = [wPartyCount]
        self.D = self.A
        self.E = 0
        # .countPoisonedLoop

        self.A = [hl]
        self.A = self.A & 1 << PSN
        self.A = self.A | self.E
        self.E = self.A
        self.BC = wPartyMon2 - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .countPoisonedLoop
        self.A = self.E
        self.A = self.A & self.A  #  are any party members poisoned?
        # Jump to z, .skipPoisonEffectAndSound
        self.B = 0x2
        # 	predef ChangeBGPalColor0_4Frames ; change BG white to dark gray for 4 frames

        self.A = SFX_POISONED
        # self.PlaySound()
        # .skipPoisonEffectAndSound

        # 	predef AnyPartyAlive

        self.A = self.D
        self.A = self.A & self.A
        # Jump to nz, .noBlackOut
        # self.EnableAutoTextBoxDrawing()
        self.A = TEXT_BLACKED_OUT
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.HL = wStatusFlags4
        # 	set BIT_BATTLE_OVER_OR_BLACKOUT, [hl]

        self.A = 0xff
        # Jump to .done
        # .noBlackOut

        self.A = 0
        # .done

        # 	ld [wOutOfBattleBlackout], a

        return

