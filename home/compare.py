class Z80_home_compare:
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
        # ; Compare strings, c bytes in length, at de and hl.

        # ; Often used to compare big endian numbers in battle calculations.

        # LABEL: StringCmp:
        self.A = [de]
        # Compare A with [hl]
        # 	ret nz

        self.DE = (self.DE + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, StringCmp
        return

