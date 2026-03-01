class Z80_data_moves_hm_moves:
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
        # ; This file is INCLUDEd twice:

        # ; - for HMMoves in home/names.asm

        # ; - for HMMoveArray in engine/pokemon/bills_pc.asm

        # 

        # 	db CUT

        # 	db FLY

        # 	db SURF

        # 	db STRENGTH

        # 	db FLASH

        # 	db -1 ; end


