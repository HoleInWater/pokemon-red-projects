class Z80_home_copy_string:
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
        # ; copies a string from de to wStringBuffer

        # LABEL: CopyToStringBuffer:
        self.HL = wStringBuffer
        # 	; fall through

        # 

        # ; copies a string from de to hl

        # LABEL: CopyString:
        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        # Compare A with "@"
        # Jump to nz, CopyString
        return

