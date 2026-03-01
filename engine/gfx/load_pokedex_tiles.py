class Z80_engine_gfx_load_pokedex_tiles:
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
        # ; Loads tile patterns for tiles used in the pokedex.

        # LABEL: LoadPokedexTilePatterns
        # self.LoadHpBarAndStatusTilePatterns()
        self.DE = PokedexTileGraphics
        self.HL = vChars2 tile $60
        # 	lb bc, BANK(PokedexTileGraphics), (PokedexTileGraphicsEnd - PokedexTileGraphics) / $10

        # self.CopyVideoData()
        self.DE = PokeballTileGraphics
        self.HL = vChars2 tile $72
        # 	lb bc, BANK(PokeballTileGraphics), 1

        # Jump to CopyVideoData  #  load pokeball tile for marking caught mons

