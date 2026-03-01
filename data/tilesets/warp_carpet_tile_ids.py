class Z80_data_tilesets_warp_carpet_tile_ids:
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
        # LABEL: WarpTileListPointers
        # 	dw .FacingDownWarpTiles

        # 	dw .FacingUpWarpTiles

        # 	dw .FacingLeftWarpTiles

        # 	dw .FacingRightWarpTiles

        # 

        # MACRO warp_carpet_tiles

        # 	IF _NARG

        # 		db \# ; all args

        # 	ENDC

        # 	db -1 ; end

        # ENDM

        # 

        # LABEL: .FacingDownWarpTiles
        # 	warp_carpet_tiles $01, $12, $17, $3D, $04, $18, $33

        # 

        # LABEL: .FacingUpWarpTiles
        # 	warp_carpet_tiles $01, $5C

        # 

        # LABEL: .FacingLeftWarpTiles
        # 	warp_carpet_tiles $1A, $4B

        # 

        # LABEL: .FacingRightWarpTiles
        # 	warp_carpet_tiles $0F, $4E


