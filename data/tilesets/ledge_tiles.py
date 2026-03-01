class Z80_data_tilesets_ledge_tiles:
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
        # LABEL: LedgeTiles
        # 	; player direction, tile player standing on, ledge tile, input required

        # 	db SPRITE_FACING_DOWN,  $2C, $37, PAD_DOWN

        # 	db SPRITE_FACING_DOWN,  $39, $36, PAD_DOWN

        # 	db SPRITE_FACING_DOWN,  $39, $37, PAD_DOWN

        # 	db SPRITE_FACING_LEFT,  $2C, $27, PAD_LEFT

        # 	db SPRITE_FACING_LEFT,  $39, $27, PAD_LEFT

        # 	db SPRITE_FACING_RIGHT, $2C, $0D, PAD_RIGHT

        # 	db SPRITE_FACING_RIGHT, $2C, $1D, PAD_RIGHT

        # 	db SPRITE_FACING_RIGHT, $39, $0D, PAD_RIGHT

        # 	db -1 ; end


