class Z80_engine_battle_move_effects_drain_hp:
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
        # LABEL: DrainHPEffect_
        self.HL = wDamage
        self.A = [hl]
        # 	srl a ; divide damage by 2

        # 	ld [hli], a

        self.A = [hl]
        # 	rr a

        # 	ld [hld], a

        self.A = self.A | [HL]  #  is damage 0?
        # Jump to nz, .getAttackerHP
        # ; if damage is 0, increase to 1 so that the attacker gains at least 1 HP

        self.HL = (self.HL + 1) & 0xFF
        # 	inc [hl]

        # .getAttackerHP

        self.HL = wBattleMonHP
        self.DE = wBattleMonMaxHP
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .addDamageToAttackerHP
        self.HL = wEnemyMonHP
        self.DE = wEnemyMonMaxHP
        # .addDamageToAttackerHP

        self.BC = wHPBarOldHP+1
        # ; copy current HP to wHPBarOldHP

        self.A = [hli]
        # 	ld [bc], a

        self.A = [hl]
        self.BC = (self.BC - 1) & 0xFF
        # 	ld [bc], a

        # ; copy max HP to wHPBarMaxHP

        self.A = [de]
        self.BC = (self.BC - 1) & 0xFF
        # 	ld [bc], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.BC = (self.BC - 1) & 0xFF
        # 	ld [bc], a

        # ; add damage to attacker's HP and copy new HP to wHPBarNewHP

        self.A = [wDamage + 1]
        self.B = [hl]
        # 	add b

        # 	ld [hld], a

        # 	ld [wHPBarNewHP], a

        self.A = [wDamage]
        self.B = [hl]
        # 	adc b

        # 	ld [hli], a

        # 	ld [wHPBarNewHP+1], a

        # Jump to c, .capToMaxHP  #  if HP > 65,535, cap to max HP
        # ; compare HP with max HP

        self.A = [hld]
        self.B = self.A
        self.A = [de]
        self.DE = (self.DE - 1) & 0xFF
        self.A = (self.A - self.B) & 0xFF
        self.A = [hli]
        self.B = self.A
        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	sbc b

        # Jump to nc, .next
        # .capToMaxHP

        self.A = [de]
        # 	ld [hld], a

        # 	ld [wHPBarNewHP], a

        self.DE = (self.DE - 1) & 0xFF
        self.A = [de]
        # 	ld [hli], a

        # 	ld [wHPBarNewHP+1], a

        self.DE = (self.DE + 1) & 0xFF
        # .next

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # 	hlcoord 10, 9

        self.A = 0x1
        # Jump to z, .next2
        # 	hlcoord 2, 2

        self.A = 0
        # .next2

        # 	ld [wHPBarType], a

        # 	predef UpdateHPBar2

        # 	predef DrawPlayerHUDAndHPBar

        # 	predef DrawEnemyHUDAndHPBar

        # 	callfar ReadPlayerMonCurHPAndStatus

        self.HL = SuckedHealthText
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerMoveEffect]
        # Jump to z, .next3
        self.A = [wEnemyMoveEffect]
        # .next3

        # Compare A with DREAM_EATER_EFFECT
        # Jump to nz, .printText
        self.HL = DreamWasEatenText
        # .printText

        # Jump to PrintText
        # 

        # LABEL: SuckedHealthText
        # 	text_far _SuckedHealthText

        # 	text_end

        # 

        # LABEL: DreamWasEatenText
        # 	text_far _DreamWasEatenText

        # 	text_end


