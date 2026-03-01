class Z80_home_reload_sprites:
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
        # ; Copy the current map's sprites' tile patterns to VRAM again after they have

        # ; been overwritten by other tile patterns.

        # LABEL: ReloadMapSpriteTilePatterns:
        self.HL = wFontLoaded
        self.A = [hl]
        # Stack operation: push af
        # 	res BIT_FONT_LOADED, [hl]

        # Stack operation: push hl
        self.A = 0
        # 	ld [wSpriteSetID], a

        # self.DisableLCD()
        # 	farcall InitMapSprites

        # self.EnableLCD()
        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hl], a

        # self.LoadPlayerSpriteGraphics()
        # self.LoadFontTilePatterns()
        # Jump to UpdateSprites

