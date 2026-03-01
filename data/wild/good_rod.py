class Z80_data_wild_good_rod:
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
        # ; random choice of 2 good rod encounters

        # LABEL: GoodRodMons
        # 	; level, species

        # 	db 10, GOLDEEN

        # 	db 10, POLIWAG


