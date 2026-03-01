class Z80_engine_overworld_daycare_exp:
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
        # LABEL: IncrementDayCareMonExp
        self.A = [wDayCareInUse]
        self.A = self.A & self.A
        # 	ret z

        self.HL = wDayCareMonExp + 2
        # 	inc [hl]

        # 	ret nz

        self.HL = (self.HL - 1) & 0xFF
        # 	inc [hl]

        # 	ret nz

        self.HL = (self.HL - 1) & 0xFF
        # 	inc [hl]

        self.A = [hl]
        # Compare A with $50
        # 	ret c

        self.A = 0x50
        # 	ld [hl], a

        return

