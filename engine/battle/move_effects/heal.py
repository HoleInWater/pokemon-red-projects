class Z80_engine_battle_move_effects_heal:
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
        # LABEL: HealEffect_
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.DE = wBattleMonHP
        self.HL = wBattleMonMaxHP
        self.A = [wPlayerMoveNum]
        # Jump to z, .healEffect
        self.DE = wEnemyMonHP
        self.HL = wEnemyMonMaxHP
        self.A = [wEnemyMoveNum]
        # .healEffect

        self.B = self.A
        self.A = [de]
        # Compare A with [hl]  #  most significant bytes comparison is ignored
        # 	        ; causes the move to miss if max HP is 255 or 511 points higher than the current HP

        self.DE = (self.DE + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = [de]
        # 	sbc [hl]

        # Jump to z, .failed  #  no effect if user's HP is already at its maximum
        self.A = self.B
        # Compare A with REST
        # Jump to nz, .healHP
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push af
        self.C = 50
        # self.DelayFrames()
        self.HL = wBattleMonStatus
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .restEffect
        self.HL = wEnemyMonStatus
        # .restEffect

        self.A = [hl]
        self.A = self.A & self.A
        # 	ld [hl], 2 ; clear status and set number of turns asleep to 2

        self.HL = StartedSleepingEffect  #  if mon didn't have an status
        # Jump to z, .printRestText
        self.HL = FellAsleepBecameHealthyText  #  if mon had an status
        # .printRestText

        # self.PrintText()
        # Stack operation: pop af
        # Stack operation: pop de
        # Stack operation: pop hl
        # .healHP

        self.A = [hld]
        # 	ld [wHPBarMaxHP], a

        self.C = self.A
        self.A = [hl]
        # 	ld [wHPBarMaxHP+1], a

        self.B = self.A
        # Jump to z, .gotHPAmountToHeal
        # ; Recover and Softboiled only heal for half the mon's max HP

        # 	srl b

        # 	rr c

        # .gotHPAmountToHeal

        # ; update HP

        self.A = [de]
        # 	ld [wHPBarOldHP], a

        # 	add c

        # 	ld [de], a

        # 	ld [wHPBarNewHP], a

        self.DE = (self.DE - 1) & 0xFF
        self.A = [de]
        # 	ld [wHPBarOldHP+1], a

        # 	adc b

        # 	ld [de], a

        # 	ld [wHPBarNewHP+1], a

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.DE = (self.DE - 1) & 0xFF
        self.A = (self.A - [HL]) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        self.A = [de]
        # 	sbc [hl]

        # Jump to c, .playAnim
        # ; copy max HP to current HP if an overflow occurred

        self.A = [hli]
        # 	ld [de], a

        # 	ld [wHPBarNewHP+1], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        # 	ld [wHPBarNewHP], a

        # .playAnim

        self.HL = PlayCurrentMoveAnimation
        # self.EffectCallBattleCore()
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # 	hlcoord 10, 9

        self.A = 0x1
        # Jump to z, .updateHPBar
        # 	hlcoord 2, 2

        self.A = 0
        # .updateHPBar

        # 	ld [wHPBarType], a

        # 	predef UpdateHPBar2

        self.HL = DrawHUDsAndHPBars
        # self.EffectCallBattleCore()
        self.HL = RegainedHealthText
        # Jump to PrintText
        # .failed

        self.C = 50
        # self.DelayFrames()
        self.HL = PrintButItFailedText_
        # Jump to EffectCallBattleCore
        # 

        # LABEL: StartedSleepingEffect
        # 	text_far _StartedSleepingEffect

        # 	text_end

        # 

        # LABEL: FellAsleepBecameHealthyText
        # 	text_far _FellAsleepBecameHealthyText

        # 	text_end

        # 

        # LABEL: RegainedHealthText
        # 	text_far _RegainedHealthText

        # 	text_end


