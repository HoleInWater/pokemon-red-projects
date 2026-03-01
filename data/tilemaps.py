class Z80_data_tilemaps:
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
        # MACRO tile_ids

        # 	dw \1

        # 	dn \3, \2

        # ENDM

        # 

        # LABEL: TileIDListPointerTable
        # ; entries correspond to TILEMAP_* constants (see constants/gfx_constants.asm)

        # 	table_width 3

        # 	; tilemap pointer, width, height

        # 	tile_ids MonTiles,               7,  7

        # 	tile_ids SlideDownMonTiles_7x5,  7,  5

        # 	tile_ids SlideDownMonTiles_7x3,  7,  3

        # 	tile_ids GengarIntroTiles1,      7,  7

        # 	tile_ids GengarIntroTiles2,      7,  7

        # 	tile_ids GengarIntroTiles3,      7,  7

        # 	tile_ids GameBoyTiles,           6,  8

        # 	tile_ids LinkCableTiles,        12,  3

        # 	assert_table_length NUM_TILEMAPS

        # 

        # LABEL: DownscaledMonTiles_5x5
        # 	INCBIN "gfx/pokemon/downscaled_5x5.tilemap"

        # 

        # LABEL: DownscaledMonTiles_3x3
        # 	INCBIN "gfx/pokemon/downscaled_3x3.tilemap"

        # 

        # LABEL: MonTiles
        # 	INCBIN "gfx/pokemon/front.tilemap"

        # 

        # LABEL: SlideDownMonTiles_7x5
        # 	INCBIN "gfx/pokemon/slide_down_7x5.tilemap"

        # 

        # LABEL: SlideDownMonTiles_7x3
        # 	INCBIN "gfx/pokemon/slide_down_7x3.tilemap"

        # 

        # LABEL: GengarIntroTiles1
        # 	INCBIN "gfx/intro/gengar_1.tilemap"

        # 

        # LABEL: GengarIntroTiles2
        # 	INCBIN "gfx/intro/gengar_2.tilemap"

        # 

        # LABEL: GengarIntroTiles3
        # 	INCBIN "gfx/intro/gengar_3.tilemap"

        # 

        # LABEL: GameBoyTiles
        # 	INCBIN "gfx/trade/game_boy.tilemap"

        # 

        # LABEL: LinkCableTiles
        # 	INCBIN "gfx/trade/link_cable.tilemap"


