class Z80_home_palettes:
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
        # LABEL: RestoreScreenTilesAndReloadTilePatterns:
        # self.ClearSprites()
        self.A = 0x1
        # 	ld [wUpdateSpritesEnabled], a

        # self.ReloadMapSpriteTilePatterns()
        # self.LoadScreenTilesFromBuffer2()
        # self.LoadTextBoxTilePatterns()
        # self.RunDefaultPaletteCommand()
        # Jump to Delay3
        # 

        # LABEL: GBPalWhiteOutWithDelay3:
        # self.GBPalWhiteOut()
        # 

        # LABEL: Delay3:
        # ; The bg map is updated each frame in thirds.

        # ; Wait three frames to let the bg map fully update.

        self.C = 3
        # Jump to DelayFrames
        # 

        # LABEL: GBPalNormal:
        # ; Reset BGP and OBP0.

        self.A = %11100100  #  3210
        # 	ldh [rBGP], a

        self.A = %11010000  #  3100
        # 	ldh [rOBP0], a

        return
        # 

        # LABEL: GBPalWhiteOut:
        # ; White out all palettes.

        self.A = 0
        # 	ldh [rBGP], a

        # 	ldh [rOBP0], a

        # 	ldh [rOBP1], a

        return
        # 

        # LABEL: RunDefaultPaletteCommand:
        self.B = SET_PAL_DEFAULT
        # LABEL: RunPaletteCommand:
        self.A = [wOnSGB]
        self.A = self.A & self.A
        # 	ret z

        # 	predef_jump _RunPaletteCommand

        # 

        # LABEL: GetHealthBarColor:
        # ; Return at hl the palette of

        # ; an HP bar e pixels long.

        self.A = self.E
        # Compare A with 27
        self.D = 0  #  green
        # Jump to nc, .gotColor
        # Compare A with 10
        self.D = (self.D + 1) & 0xFF  #  yellow
        # Jump to nc, .gotColor
        self.D = (self.D + 1) & 0xFF  #  red
        # .gotColor

        # 	ld [hl], d

        return

