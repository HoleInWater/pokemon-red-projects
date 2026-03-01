class Z80_data_tilesets_warp_pad_hole_tile_ids:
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
        # LABEL: WarpPadAndHoleData
        # 	; tileset id, tile id, value for [wStandingOnWarpPadOrHole]

        # 	db FACILITY, $20, 1 ; warp pad

        # 	db FACILITY, $11, 2 ; hole

        # 	db CAVERN,   $22, 2 ; hole

        # 	db INTERIOR, $55, 1 ; warp pad

        # 	db -1 ; end


