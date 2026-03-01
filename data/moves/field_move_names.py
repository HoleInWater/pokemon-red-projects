class Z80_data_moves_field_move_names:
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
        # ; see also FieldMoveDisplayData

        # LABEL: FieldMoveNames
        # 	db "CUT@"

        # 	db "FLY@"

        # 	db "@"

        # 	db "SURF@"

        # 	db "STRENGTH@"

        # 	db "FLASH@"

        # 	db "DIG@"

        # 	db "TELEPORT@"

        # 	db "SOFTBOILED@"


