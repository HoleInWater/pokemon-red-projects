class Z80_macros_code:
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
        # ; Syntactic sugar macros

        # 

        # MACRO lb ; r, hi, lo

        # 	ld \1, ((\2) & $ff) << 8 + ((\3) & $ff)

        # ENDM

        # 

        # MACRO ldpal

        # 	ld \1, \2 << 6 | \3 << 4 | \4 << 2 | \5

        # ENDM

        # 

        # ; Design patterns

        # 

        # MACRO dict

        # 	IF \1 == 0

        self.A = self.A & self.A
        # 	ELSE

        # Compare A with \1
        # 	ENDC

        # Jump to z, \2
        # ENDM


