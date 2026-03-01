class Z80_home_array:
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
        # ; skips a text entries, each of size NAME_LENGTH (like trainer name, OT name, rival name, ...)

        # ; hl: base pointer, will be incremented by NAME_LENGTH * a

        # LABEL: SkipFixedLengthTextEntries:
        self.A = self.A & self.A
        # 	ret z

        self.BC = 0xNAME_LENGT
        # .skipLoop

        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .skipLoop
        return
        # 

        # LABEL: AddNTimes:
        # ; add bc to hl a times

        self.A = self.A & self.A
        # 	ret z

        # .loop

        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        return

