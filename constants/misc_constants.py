class Z80_constants_misc_constants:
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
        # ; Boolean checks

        # DEF FALSE EQU 0

        # DEF TRUE  EQU 1

        # 

        # ; flag operations

        # 	const_def

        # 	const FLAG_RESET ; 0

        # 	const FLAG_SET   ; 1

        # 	const FLAG_TEST  ; 2

        # 

        # ; input

        # DEF NO_INPUT EQU 0

        # 

        # ; SGB command MLT_REQ can be used to detect SGB hardware

        # DEF JOYP_SGB_MLT_REQ EQU %00000011


