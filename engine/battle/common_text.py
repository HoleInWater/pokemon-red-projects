class Z80_engine_battle_common_text:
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
        # LABEL: PrintBeginningBattleText
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .trainerBattle
        self.A = [wCurMap]
        # Compare A with POKEMON_TOWER_3F
        # Jump to c, .notPokemonTower
        # Compare A with POKEMON_TOWER_7F + 1
        # Jump to c, .pokemonTower
        # .notPokemonTower

        self.A = [wEnemyMonSpecies2]
        # self.PlayCry()
        self.HL = WildMonAppearedText
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to z, .notFishing
        self.HL = HookedMonAttackedText
        # .notFishing

        # Jump to .wildBattle
        # .trainerBattle

        # self..playSFX()
        self.C = 20
        # self.DelayFrames()
        self.HL = TrainerWantsToFightText
        # .wildBattle

        # Stack operation: push hl
        # 	callfar DrawAllPokeballs

        # Stack operation: pop hl
        # self.PrintText()
        # Jump to .done
        # .pokemonTower

        self.B = SILPH_SCOPE
        # self.IsItemInBag()
        self.A = [wEnemyMonSpecies2]
        # 	ld [wCurPartySpecies], a

        # Compare A with RESTLESS_SOUL
        # Jump to z, .isMarowak
        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, .noSilphScope
        # 	callfar LoadEnemyMonData

        # Jump to .notPokemonTower
        # .noSilphScope

        self.HL = EnemyAppearedText
        # self.PrintText()
        self.HL = GhostCantBeIDdText
        # self.PrintText()
        # Jump to .done
        # .isMarowak

        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, .noSilphScope
        self.HL = EnemyAppearedText
        # self.PrintText()
        self.HL = UnveiledGhostText
        # self.PrintText()
        # 	callfar LoadEnemyMonData

        # 	callfar MarowakAnim

        self.HL = WildMonAppearedText
        # self.PrintText()
        # 

        # .playSFX

        self.A = 0
        # 	ld [wFrequencyModifier], a

        self.A = 0x80
        # 	ld [wTempoModifier], a

        self.A = SFX_SILPH_SCOPE
        # self.PlaySound()
        # Jump to WaitForSoundToFinish
        # .done

        return
        # 

        # LABEL: WildMonAppearedText
        # 	text_far _WildMonAppearedText

        # 	text_end

        # 

        # LABEL: HookedMonAttackedText
        # 	text_far _HookedMonAttackedText

        # 	text_end

        # 

        # LABEL: EnemyAppearedText
        # 	text_far _EnemyAppearedText

        # 	text_end

        # 

        # LABEL: TrainerWantsToFightText
        # 	text_far _TrainerWantsToFightText

        # 	text_end

        # 

        # LABEL: UnveiledGhostText
        # 	text_far _UnveiledGhostText

        # 	text_end

        # 

        # LABEL: GhostCantBeIDdText
        # 	text_far _GhostCantBeIDdText

        # 	text_end

        # 

        # LABEL: PrintSendOutMonMessage
        self.HL = wEnemyMonHP
        self.A = [hli]
        self.A = self.A | [HL]
        self.HL = GoText
        # Jump to z, .printText
        self.A = 0
        # 	ldh [hMultiplicand], a

        self.HL = wEnemyMonHP
        self.A = [hli]
        # 	ld [wLastSwitchInEnemyMonHP], a

        # 	ldh [hMultiplicand + 1], a

        self.A = [hl]
        # 	ld [wLastSwitchInEnemyMonHP + 1], a

        # 	ldh [hMultiplicand + 2], a

        self.A = 25
        # 	ldh [hMultiplier], a

        # self.Multiply()
        self.HL = wEnemyMonMaxHP
        self.A = [hli]
        self.B = [hl]
        # 	srl a

        # 	rr b

        # 	srl a

        # 	rr b

        self.A = self.B
        self.B = 4
        # 	ldh [hDivisor], a ; enemy mon max HP divided by 4

        # self.Divide()
        # 	ldh a, [hQuotient + 3] ; a = (enemy mon current HP * 25) / (enemy max HP / 4); this approximates the current percentage of max HP

        self.HL = GoText  #  70% or greater
        # Compare A with 70
        # Jump to nc, .printText
        self.HL = DoItText  #  40% - 69%
        # Compare A with 40
        # Jump to nc, .printText
        self.HL = GetmText  #  10% - 39%
        # Compare A with 10
        # Jump to nc, .printText
        self.HL = EnemysWeakText  #  0% - 9%
        # .printText

        # Jump to PrintText
        # 

        # LABEL: GoText
        # 	text_far _GoText

        # 	text_asm

        # Jump to PrintPlayerMon1Text
        # 

        # LABEL: DoItText
        # 	text_far _DoItText

        # 	text_asm

        # Jump to PrintPlayerMon1Text
        # 

        # LABEL: GetmText
        # 	text_far _GetmText

        # 	text_asm

        # Jump to PrintPlayerMon1Text
        # 

        # LABEL: EnemysWeakText
        # 	text_far _EnemysWeakText

        # 	text_asm

        # 

        # LABEL: PrintPlayerMon1Text
        self.HL = PlayerMon1Text
        return
        # 

        # LABEL: PlayerMon1Text
        # 	text_far _PlayerMon1Text

        # 	text_end

        # 

        # LABEL: RetreatMon
        self.HL = PlayerMon2Text
        # Jump to PrintText
        # 

        # LABEL: PlayerMon2Text
        # 	text_far _PlayerMon2Text

        # 	text_asm

        # Stack operation: push de
        # Stack operation: push bc
        self.HL = wEnemyMonHP + 1
        self.DE = wLastSwitchInEnemyMonHP + 1
        self.B = [hl]
        self.HL = (self.HL - 1) & 0xFF
        self.A = [de]
        self.A = (self.A - self.B) & 0xFF
        # 	ldh [hMultiplicand + 2], a

        self.DE = (self.DE - 1) & 0xFF
        self.B = [hl]
        self.A = [de]
        # 	sbc b

        # 	ldh [hMultiplicand + 1], a

        self.A = 25
        # 	ldh [hMultiplier], a

        # self.Multiply()
        self.HL = wEnemyMonMaxHP
        self.A = [hli]
        self.B = [hl]
        # 	srl a

        # 	rr b

        # 	srl a

        # 	rr b

        self.A = self.B
        self.B = 4
        # 	ldh [hDivisor], a

        # self.Divide()
        # Stack operation: pop bc
        # Stack operation: pop de
        # 	ldh a, [hQuotient + 3] ; a = ((LastSwitchInEnemyMonHP - CurrentEnemyMonHP) / 25) / (EnemyMonMaxHP / 4)

        # ; Assuming that the enemy mon hasn't gained HP since the last switch in,

        # ; a approximates the percentage that the enemy mon's total HP has decreased

        # ; since the last switch in.

        # ; If the enemy mon has gained HP, then a is garbage due to wrap-around and

        # ; can fall in any of the ranges below.

        self.HL = EnoughText  #  HP stayed the same
        self.A = self.A & self.A
        # 	ret z

        self.HL = ComeBackText  #  HP went down 1% - 29%
        # Compare A with 30
        # 	ret c

        self.HL = OKExclamationText  #  HP went down 30% - 69%
        # Compare A with 70
        # 	ret c

        self.HL = GoodText  #  HP went down 70% or more
        return
        # 

        # LABEL: EnoughText
        # 	text_far _EnoughText

        # 	text_asm

        # Jump to PrintComeBackText
        # 

        # LABEL: OKExclamationText
        # 	text_far _OKExclamationText

        # 	text_asm

        # Jump to PrintComeBackText
        # 

        # LABEL: GoodText
        # 	text_far _GoodText

        # 	text_asm

        # Jump to PrintComeBackText
        # 

        # LABEL: PrintComeBackText
        self.HL = ComeBackText
        return
        # 

        # LABEL: ComeBackText
        # 	text_far _ComeBackText

        # 	text_end


