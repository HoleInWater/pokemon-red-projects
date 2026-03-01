class Z80_engine_battle_move_effects_one_hit_ko:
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
        # LABEL: OneHitKOEffect_
        self.HL = wDamage
        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], a ; set the damage output to zero

        self.A = (self.A - 1) & 0xFF
        # 	ld [wCriticalHitOrOHKO], a

        self.HL = wBattleMonSpeed + 1
        self.DE = wEnemyMonSpeed + 1
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .compareSpeed
        self.HL = wEnemyMonSpeed + 1
        self.DE = wBattleMonSpeed + 1
        # .compareSpeed

        # ; set damage to 65535 and OHKO flag is the user's current speed is higher than the target's

        self.A = [de]
        self.DE = (self.DE - 1) & 0xFF
        self.B = self.A
        self.A = [hld]
        self.A = (self.A - self.B) & 0xFF
        self.A = [de]
        self.B = self.A
        self.A = [hl]
        # 	sbc b

        # Jump to c, .userIsSlower
        self.HL = wDamage
        self.A = 0xff
        # 	ld [hli], a

        # 	ld [hl], a

        self.A = 0x2
        # 	ld [wCriticalHitOrOHKO], a

        return
        # .userIsSlower

        # ; keep damage at 0 and set move missed flag if target's current speed is higher instead

        self.A = 0x1
        # 	ld [wMoveMissed], a

        return

