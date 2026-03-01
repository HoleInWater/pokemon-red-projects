class Z80_engine_movie_trade2:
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
        # LABEL: Trade_PrintPlayerMonInfoText
        # 	hlcoord 5, 0

        self.DE = Trade_MonInfoText
        # self.PlaceString()
        self.A = [wTradedPlayerMonSpecies]
        # 	ld [wPokedexNum], a

        # 	predef IndexToPokedex

        # 	hlcoord 9, 0

        self.DE = wPokedexNum
        # 	lb bc, LEADING_ZEROES | 1, 3

        # self.PrintNumber()
        # 	hlcoord 5, 2

        self.DE = wStringBuffer
        # self.PlaceString()
        # 	hlcoord 8, 4

        self.DE = wTradedPlayerMonOT
        # self.PlaceString()
        # 	hlcoord 8, 6

        self.DE = wTradedPlayerMonOTID
        # 	lb bc, LEADING_ZEROES | 2, 5

        # Jump to PrintNumber
        # 

        # LABEL: Trade_PrintEnemyMonInfoText
        # 	hlcoord 5, 10

        self.DE = Trade_MonInfoText
        # self.PlaceString()
        self.A = [wTradedEnemyMonSpecies]
        # 	ld [wPokedexNum], a

        # 	predef IndexToPokedex

        # 	hlcoord 9, 10

        self.DE = wPokedexNum
        # 	lb bc, LEADING_ZEROES | 1, 3

        # self.PrintNumber()
        # 	hlcoord 5, 12

        self.DE = wNameBuffer
        # self.PlaceString()
        # 	hlcoord 8, 14

        self.DE = wTradedEnemyMonOT
        # self.PlaceString()
        # 	hlcoord 8, 16

        self.DE = wTradedEnemyMonOTID
        # 	lb bc, LEADING_ZEROES | 2, 5

        # Jump to PrintNumber
        # 

        # LABEL: Trade_MonInfoText
        # 	db   "──№<DOT>"

        # 	next ""

        # 	next "OT/"

        # 	next "<ID>№<DOT>@"


