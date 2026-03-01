class Z80_data_moves_tmhm_moves:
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
        # ; The add_hm and add_tm macros in constants/item_constants.asm simultaneously

        # ; define constants for the item IDs and for the corresponding move values.

        # 

        # LABEL: TechnicalMachines
        # 	table_width 1

        # 

        # FOR n, 1, NUM_TMS + 1

        # 	db TM{02d:n}_MOVE

        # ENDR

        # 	assert_table_length NUM_TMS

        # 

        # FOR n, 1, NUM_HMS + 1

        # 	db HM{02d:n}_MOVE

        # ENDR

        # 	assert_table_length NUM_TM_HM


