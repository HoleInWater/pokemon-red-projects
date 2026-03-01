class Z80_engine_movie_oak_speech_clear_save:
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
        # LABEL: DoClearSaveDialogue
        # self.ClearScreen()
        # self.RunDefaultPaletteCommand()
        # self.LoadFontTilePatterns()
        # self.LoadTextBoxTilePatterns()
        self.HL = ClearSaveDataText
        # self.PrintText()
        # 	hlcoord 14, 7

        # 	lb bc, 8, 15

        self.A = NO_YES_MENU
        # 	ld [wTwoOptionMenuID], a

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, Init
        # 	farcall ClearAllSRAMBanks

        # Jump to Init
        # 

        # LABEL: ClearSaveDataText
        # 	text_far _ClearSaveDataText

        # 	text_end


