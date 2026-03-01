class Z80_engine_battle_move_effects_leech_seed:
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
        # LABEL: LeechSeedEffect_
        # 	callfar MoveHitTest

        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to nz, .moveMissed
        self.HL = wEnemyBattleStatus2
        self.DE = wEnemyMonType1
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .leechSeedEffect
        self.HL = wPlayerBattleStatus2
        self.DE = wBattleMonType1
        # .leechSeedEffect

        # ; miss if the target is grass-type or already seeded

        self.A = [de]
        # Compare A with GRASS
        # Jump to z, .moveMissed
        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # Compare A with GRASS
        # Jump to z, .moveMissed
        # 	bit SEEDED, [hl]

        # Jump to nz, .moveMissed
        # 	set SEEDED, [hl]

        # 	callfar PlayCurrentMoveAnimation

        self.HL = WasSeededText
        # Jump to PrintText
        # .moveMissed

        self.C = 50
        # self.DelayFrames()
        self.HL = EvadedAttackText
        # Jump to PrintText
        # 

        # LABEL: WasSeededText
        # 	text_far _WasSeededText

        # 	text_end

        # 

        # LABEL: EvadedAttackText
        # 	text_far _EvadedAttackText

        # 	text_end


