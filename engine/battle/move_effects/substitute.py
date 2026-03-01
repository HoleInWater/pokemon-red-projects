class Z80_engine_battle_move_effects_substitute:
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
        # LABEL: SubstituteEffect_
        self.C = 50
        # self.DelayFrames()
        self.HL = wBattleMonMaxHP
        self.DE = wPlayerSubstituteHP
        self.BC = wPlayerBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .notEnemy
        self.HL = wEnemyMonMaxHP
        self.DE = wEnemySubstituteHP
        self.BC = wEnemyBattleStatus2
        # .notEnemy

        self.A = [bc]
        # 	bit HAS_SUBSTITUTE_UP, a ; user already has substitute?

        # Jump to nz, .alreadyHasSubstitute
        # ; quarter health to remove from user

        # ; assumes max HP is 1023 or lower

        # Stack operation: push bc
        self.A = [hli]
        self.B = [hl]
        # 	srl a

        # 	rr b

        # 	srl a

        # 	rr b ; max hp / 4

        # Stack operation: push de
        self.DE = wBattleMonHP - wBattleMonMaxHP
        self.HL = (self.HL + DE) & 0xFF  #  point hl to current HP low byte
        # Stack operation: pop de
        self.A = self.B
        # 	ld [de], a ; save copy of HP to subtract in wPlayerSubstituteHP/wEnemySubstituteHP

        self.A = [hld]
        # ; subtract [max hp / 4] to current HP

        self.A = (self.A - self.B) & 0xFF
        self.D = self.A
        self.A = [hl]
        # 	sbc 0

        # Stack operation: pop bc
        # Jump to c, .notEnoughHP  #  underflow means user would be left with negative health
        #                            ; bug: since it only branches on carry, it will possibly leave user with 0 HP

        # .userHasZeroOrMoreHP

        # 	ld [hli], a ; save resulting HP after subtraction into current HP

        # 	ld [hl], d

        self.H = self.B
        self.L = self.C
        # 	set HAS_SUBSTITUTE_UP, [hl]

        self.A = [wOptions]
        # 	bit BIT_BATTLE_ANIMATION, a

        self.HL = PlayCurrentMoveAnimation
        self.B = BANK(PlayCurrentMoveAnimation)
        # Jump to z, .animationEnabled
        self.HL = AnimationSubstitute
        self.B = BANK(AnimationSubstitute)
        # .animationEnabled

        # self.Bankswitch()  #  jump to routine depending on animation setting
        self.HL = SubstituteText
        # self.PrintText()
        # 	jpfar DrawHUDsAndHPBars

        # .alreadyHasSubstitute

        self.HL = HasSubstituteText
        # Jump to .printText
        # .notEnoughHP

        self.HL = TooWeakSubstituteText
        # .printText

        # Jump to PrintText
        # 

        # LABEL: SubstituteText
        # 	text_far _SubstituteText

        # 	text_end

        # 

        # LABEL: HasSubstituteText
        # 	text_far _HasSubstituteText

        # 	text_end

        # 

        # LABEL: TooWeakSubstituteText
        # 	text_far _TooWeakSubstituteText

        # 	text_end


