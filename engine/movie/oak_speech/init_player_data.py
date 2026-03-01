class Z80_engine_movie_oak_speech_init_player_data:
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
        # LABEL: InitPlayerData
        # LABEL: InitPlayerData2
        # 

        # self.Random()
        # 	ldh a, [hRandomSub]

        # 	ld [wPlayerID], a

        # 

        # self.Random()
        # 	ldh a, [hRandomAdd]

        # 	ld [wPlayerID + 1], a

        # 

        self.A = 0xff
        # 	ld [wUnusedPlayerDataByte], a

        # 

        self.HL = wPartyCount
        # self.InitializeEmptyList()
        self.HL = wBoxCount
        # self.InitializeEmptyList()
        self.HL = wNumBagItems
        # self.InitializeEmptyList()
        self.HL = wNumBoxItems
        # self.InitializeEmptyList()
        # 

        # DEF START_MONEY EQU $3000

        self.HL = wPlayerMoney + 1
        self.A = HIGH(START_MONEY)
        # 	ld [hld], a

        self.A = 0  #  LOW(START_MONEY)
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], a

        # 

        # 	ld [wMonDataLocation], a

        # 

        self.HL = wObtainedBadges
        # 	ld [hli], a

        # 	ASSERT wObtainedBadges + 1 == wUnusedObtainedBadges

        # 	ld [hl], a

        # 

        self.HL = wPlayerCoins
        # 	ld [hli], a

        # 	ld [hl], a

        # 

        self.HL = wGameProgressFlags
        self.BC = wGameProgressFlagsEnd - wGameProgressFlags
        # self.FillMemory()  #  clear all game progress flags
        # 

        # Jump to InitializeMissableObjectsFlags
        # 

        # LABEL: InitializeEmptyList
        self.A = 0  #  count
        # 	ld [hli], a

        self.A = (self.A - 1) & 0xFF  #  terminator
        # 	ld [hl], a

        return

