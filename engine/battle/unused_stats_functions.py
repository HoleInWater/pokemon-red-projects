class Z80_engine_battle_unused_stats_functions:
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
        # ; does nothing since no stats are ever selected (barring glitches)

        # LABEL: DoubleSelectedStats
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerStatsToDouble]
        self.HL = wBattleMonAttack + 1
        # Jump to z, .notEnemyTurn
        self.A = [wEnemyStatsToDouble]
        self.HL = wEnemyMonAttack + 1
        # .notEnemyTurn

        self.C = 4
        self.B = self.A
        # .loop

        # 	srl b

        # self.c, .doubleStat()
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # 	ret z

        # Jump to .loop
        # 

        # .doubleStat

        self.A = [hl]
        # 	add a

        # 	ld [hld], a

        self.A = [hl]
        # 	rl a

        # 	ld [hli], a

        return
        # 

        # ; does nothing since no stats are ever selected (barring glitches)

        # LABEL: HalveSelectedStats
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerStatsToHalve]
        self.HL = wBattleMonAttack
        # Jump to z, .notEnemyTurn
        self.A = [wEnemyStatsToHalve]
        self.HL = wEnemyMonAttack
        # .notEnemyTurn

        self.C = 4
        self.B = self.A
        # .loop

        # 	srl b

        # self.c, .halveStat()
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # 	ret z

        # Jump to .loop
        # 

        # .halveStat

        self.A = [hl]
        # 	srl a

        # 	ld [hli], a

        # 	rr [hl]

        self.A = self.A | [HL]
        # Jump to nz, .nonzeroStat
        # 	ld [hl], 1

        # .nonzeroStat

        self.HL = (self.HL - 1) & 0xFF
        return

