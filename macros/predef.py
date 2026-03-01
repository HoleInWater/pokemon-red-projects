class Z80_macros_predef:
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
        # MACRO predef_id

        self.A = (\1Predef - PredefPointers) / 3
        # ENDM

        # 

        # MACRO predef

        # 	predef_id \1

        # self.Predef()
        # ENDM

        # 

        # MACRO predef_jump

        # 	predef_id \1

        # Jump to Predef
        # ENDM

        # 

        # 

        # MACRO tx_pre_id

        self.A = (\1_id - TextPredefs) / 2 + 1
        # ENDM

        # 

        # MACRO tx_pre

        # 	tx_pre_id \1

        # self.PrintPredefTextID()
        # ENDM

        # 

        # MACRO tx_pre_jump

        # 	tx_pre_id \1

        # Jump to PrintPredefTextID
        # ENDM

        # 

        # MACRO db_tx_pre

        # 	db (\1_id - TextPredefs) / 2 + 1

        # ENDM


