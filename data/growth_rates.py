class Z80_data_growth_rates:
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
        # MACRO growth_rate

        # ; [1]/[2]*n**3 + [3]*n**2 + [4]*n - [5]

        # 	dn \1, \2

        # 	if \3 < 0

        # 		db -\3 | $80 ; signed magnitude

        # 	else

        # 		db \3

        # 	endc

        # 	db \4, \5

        # ENDM

        # 

        # LABEL: GrowthRateTable
        # ; entries correspond to GROWTH_* (see constants/pokemon_data_constants.asm)

        # 	table_width 4

        # 	growth_rate 1, 1,   0,   0,   0 ; Medium Fast

        # 	growth_rate 3, 4,  10,   0,  30 ; Slightly Fast

        # 	growth_rate 3, 4,  20,   0,  70 ; Slightly Slow

        # 	growth_rate 6, 5, -15, 100, 140 ; Medium Slow

        # 	growth_rate 4, 5,   0,   0,   0 ; Fast

        # 	growth_rate 5, 4,   0,   0,   0 ; Slow

        # 	assert_table_length NUM_GROWTH_RATES


