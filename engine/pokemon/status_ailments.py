class Z80_engine_pokemon_status_ailments:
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
        # LABEL: PrintStatusAilment:
        self.A = [de]
        # 	bit PSN, a

        # Jump to nz, .psn
        # 	bit BRN, a

        # Jump to nz, .brn
        # 	bit FRZ, a

        # Jump to nz, .frz
        # 	bit PAR, a

        # Jump to nz, .par
        self.A = self.A & SLP_MASK
        # 	ret z

        self.A = "S"
        # 	ld [hli], a

        self.A = "L"
        # 	ld [hli], a

        # 	ld [hl], "P"

        return
        # .psn

        self.A = "P"
        # 	ld [hli], a

        self.A = "S"
        # 	ld [hli], a

        # 	ld [hl], "N"

        return
        # .brn

        self.A = "B"
        # 	ld [hli], a

        self.A = "R"
        # 	ld [hli], a

        # 	ld [hl], "N"

        return
        # .frz

        self.A = "F"
        # 	ld [hli], a

        self.A = "R"
        # 	ld [hli], a

        # 	ld [hl], "Z"

        return
        # .par

        self.A = "P"
        # 	ld [hli], a

        self.A = "A"
        # 	ld [hli], a

        # 	ld [hl], "R"

        return

