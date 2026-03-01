class Z80_macros_const:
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
        # ; Enumerate constants

        # 

        # MACRO const_def

        # 	IF _NARG >= 1

        # 		DEF const_value = \1

        # 	ELSE

        # 		DEF const_value = 0

        # 	ENDC

        # 	IF _NARG >= 2

        # 		DEF const_inc = \2

        # 	ELSE

        # 		DEF const_inc = 1

        # 	ENDC

        # ENDM

        # 

        # MACRO const

        # 	DEF \1 EQU const_value

        # 	DEF const_value += const_inc

        # ENDM

        # 

        # MACRO const_export

        # 	const \1

        # 	EXPORT \1

        # ENDM

        # 

        # MACRO shift_const

        # 	DEF \1 EQU 1 << const_value

        # 	DEF const_value += const_inc

        # ENDM

        # 

        # MACRO const_skip

        # 	if _NARG >= 1

        # 		DEF const_value += const_inc * (\1)

        # 	else

        # 		DEF const_value += const_inc

        # 	endc

        # ENDM

        # 

        # MACRO const_next

        # 	if (const_value > 0 && \1 < const_value) || (const_value < 0 && \1 > const_value)

        # 		fail "const_next cannot go backwards from {const_value} to \1"

        # 	else

        # 		DEF const_value = \1

        # 	endc

        # ENDM

        # 

        # MACRO dw_const

        # 	dw \1

        # 	const \2

        # ENDM

        # 

        # MACRO rb_skip

        # 	IF _NARG == 1

        # 		rsset _RS + \1

        # 	ELSE

        # 		rsset _RS + 1

        # 	ENDC

        # ENDM


