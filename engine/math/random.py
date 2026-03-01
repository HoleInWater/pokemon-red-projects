class Z80_engine_math_random:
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
        # LABEL: Random_:
        # ; Generate a random 16-bit value.

        # 	ldh a, [rDIV]

        self.B = self.A
        # 	ldh a, [hRandomAdd]

        # 	adc b

        # 	ldh [hRandomAdd], a

        # 	ldh a, [rDIV]

        self.B = self.A
        # 	ldh a, [hRandomSub]

        # 	sbc b

        # 	ldh [hRandomSub], a

        return

