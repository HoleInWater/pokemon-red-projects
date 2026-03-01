class Z80_home_math:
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
        # ; function to do multiplication

        # ; all values are big endian

        # ; INPUT

        # ; FF96-FF98 =  multiplicand

        # ; FF99 = multiplier

        # ; OUTPUT

        # ; FF95-FF98 = product

        # LABEL: Multiply:
        # Stack operation: push hl
        # Stack operation: push bc
        # 	callfar _Multiply

        # Stack operation: pop bc
        # Stack operation: pop hl
        return
        # 

        # ; function to do division

        # ; all values are big endian

        # ; INPUT

        # ; FF95-FF98 = dividend

        # ; FF99 = divisor

        # ; b = number of bytes in the dividend (starting from FF95)

        # ; OUTPUT

        # ; FF95-FF98 = quotient

        # ; FF99 = remainder

        # LABEL: Divide:
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	homecall _Divide

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return

