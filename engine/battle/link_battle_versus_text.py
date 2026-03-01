class Z80_engine_battle_link_battle_versus_text:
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
        # ; display "[player] VS [enemy]" text box with pokeballs representing their parties next to the names

        # LABEL: DisplayLinkBattleVersusTextBox
        # self.LoadTextBoxTilePatterns()
        # 	hlcoord 3, 4

        self.B = 7
        self.C = 12
        # self.TextBoxBorder()
        # 	hlcoord 4, 5

        self.DE = wPlayerName
        # self.PlaceString()
        # 	hlcoord 4, 10

        self.DE = wLinkEnemyTrainerName
        # self.PlaceString()
        # ; place bold "VS" tiles between the names

        # 	hlcoord 9, 8

        self.A = "<BOLD_V>"
        # 	ld [hli], a

        # 	ld [hl], "<BOLD_S>"

        self.A = 0
        # 	ld [wUpdateSpritesEnabled], a

        # 	callfar SetupPlayerAndEnemyPokeballs

        self.C = 150
        # Jump to DelayFrames

