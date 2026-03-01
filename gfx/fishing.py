class Z80_gfx_fishing:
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
        # RedFishingTilesFront: INCBIN "gfx/overworld/red_fish_front.2bpp"

        # RedFishingTilesBack:  INCBIN "gfx/overworld/red_fish_back.2bpp"

        # RedFishingTilesSide:  INCBIN "gfx/overworld/red_fish_side.2bpp"

        # RedFishingRodTiles:   INCBIN "gfx/overworld/fishing_rod.2bpp"


