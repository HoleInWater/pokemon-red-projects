class Z80_engine_battle_move_effects_recoil:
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
        # LABEL: RecoilEffect_
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerMoveNum]
        self.HL = wBattleMonMaxHP
        # Jump to z, .recoilEffect
        self.A = [wEnemyMoveNum]
        self.HL = wEnemyMonMaxHP
        # .recoilEffect

        self.D = self.A
        self.A = [wDamage]
        self.B = self.A
        self.A = [wDamage + 1]
        self.C = self.A
        # 	srl b

        # 	rr c

        self.A = self.D
        # Compare A with STRUGGLE  #  struggle deals 50% recoil damage
        # Jump to z, .gotRecoilDamage
        # 	srl b

        # 	rr c

        # .gotRecoilDamage

        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, .updateHP
        self.C = (self.C + 1) & 0xFF  #  minimum recoil damage is 1
        # .updateHP

        # ; subtract HP from user due to the recoil damage

        self.A = [hli]
        # 	ld [wHPBarMaxHP+1], a

        self.A = [hl]
        # 	ld [wHPBarMaxHP], a

        # Stack operation: push bc
        self.BC = wBattleMonHP - wBattleMonMaxHP
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.A = [hl]
        # 	ld [wHPBarOldHP], a

        self.A = (self.A - self.C) & 0xFF
        # 	ld [hld], a

        # 	ld [wHPBarNewHP], a

        self.A = [hl]
        # 	ld [wHPBarOldHP+1], a

        # 	sbc b

        # 	ld [hl], a

        # 	ld [wHPBarNewHP+1], a

        # Jump to nc, .getHPBarCoords
        # ; if recoil damage is higher than the Pokemon's HP, set its HP to 0

        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], a

        self.HL = wHPBarNewHP
        # 	ld [hli], a

        # 	ld [hl], a

        # .getHPBarCoords

        # 	hlcoord 10, 9

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = 0x1
        # Jump to z, .updateHPBar
        # 	hlcoord 2, 2

        self.A = 0
        # .updateHPBar

        # 	ld [wHPBarType], a

        # 	predef UpdateHPBar2

        self.HL = HitWithRecoilText
        # Jump to PrintText
        # LABEL: HitWithRecoilText
        # 	text_far _HitWithRecoilText

        # 	text_end


