class Z80_home_start:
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
        # LABEL: _Start:
        # Compare A with BOOTUP_A_CGB
        # Jump to z, .cgb
        self.A = 0
        # Jump to .ok
        # .cgb

        self.A = FALSE
        # .ok

        # 	ld [wOnCGB], a

        # Jump to Init

