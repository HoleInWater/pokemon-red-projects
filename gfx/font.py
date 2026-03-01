class Z80_gfx_font:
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
        # PokemonLogoGraphics: INCBIN "gfx/title/pokemon_logo.2bpp"

        # FontGraphics:: INCBIN "gfx/font/font.1bpp"

        # LABEL: FontGraphicsEnd:
        # 

        # ABTiles: INCBIN "gfx/font/AB.2bpp"

        # 

        # HpBarAndStatusGraphics:: INCBIN "gfx/font/font_battle_extra.2bpp"

        # LABEL: HpBarAndStatusGraphicsEnd:
        # 

        # BattleHudTiles1: INCBIN "gfx/battle/battle_hud_1.1bpp"

        # LABEL: BattleHudTiles1End
        # BattleHudTiles2: INCBIN "gfx/battle/battle_hud_2.1bpp"

        # BattleHudTiles3: INCBIN "gfx/battle/battle_hud_3.1bpp"

        # LABEL: BattleHudTiles3End
        # 

        # NintendoCopyrightLogoGraphics: INCBIN "gfx/splash/copyright.2bpp"

        # 

        # GameFreakLogoGraphics: INCBIN "gfx/title/gamefreak_inc.2bpp"

        # LABEL: GameFreakLogoGraphicsEnd
        # 

        # TextBoxGraphics:: INCBIN "gfx/font/font_extra.2bpp"

        # LABEL: TextBoxGraphicsEnd:
        # 

        # PokedexTileGraphics: INCBIN "gfx/pokedex/pokedex.2bpp"

        # LABEL: PokedexTileGraphicsEnd
        # 

        # WorldMapTileGraphics: INCBIN "gfx/town_map/town_map.2bpp"

        # LABEL: WorldMapTileGraphicsEnd
        # 

        # PlayerCharacterTitleGraphics: INCBIN "gfx/title/player.2bpp"

        # LABEL: PlayerCharacterTitleGraphicsEnd

