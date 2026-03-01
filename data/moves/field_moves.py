class Z80_data_moves_field_moves:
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
        # LABEL: FieldMoveDisplayData
        # 	; move id, FieldMoveNames index, leftmost tile

        # 	; (leftmost tile = -1 + tile column in which the first

        # 	;  letter of the move's name should be displayed)

        # 	db CUT,        1, $0C

        # 	db FLY,        2, $0C

        # 	db ANIM_B4,    3, $0C ; unused

        # 	db SURF,       4, $0C

        # 	db STRENGTH,   5, $0A

        # 	db FLASH,      6, $0C

        # 	db DIG,        7, $0C

        # 	db TELEPORT,   8, $0A

        # 	db SOFTBOILED, 9, $08

        # 	db -1 ; end


