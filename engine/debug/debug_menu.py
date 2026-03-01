class Z80_engine_debug_debug_menu:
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
        # LABEL: DebugMenu
        # IF DEF(_DEBUG)

        # self.ClearScreen()
        # 

        # 	; These debug names are used for TestBattle.

        # 	; StartNewGameDebug uses the debug names from PrepareOakSpeech.

        self.HL = DebugBattlePlayerName
        self.DE = wPlayerName
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # 

        self.HL = DebugBattleRivalName
        self.DE = wRivalName
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # 

        # self.LoadFontTilePatterns()
        # self.LoadHpBarAndStatusTilePatterns()
        # self.ClearSprites()
        # self.RunDefaultPaletteCommand()
        # 

        # 	hlcoord 5, 6

        self.B = 3
        self.C = 9
        # self.TextBoxBorder()
        # 

        # 	hlcoord 7, 7

        self.DE = DebugMenuOptions
        # self.PlaceString()
        # 

        self.A = TEXT_DELAY_MEDIUM
        # 	ld [wOptions], a

        # 

        self.A = PAD_A | PAD_B | PAD_START
        # 	ld [wMenuWatchedKeys], a

        self.A = 0
        # 	ld [wMenuJoypadPollCount], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wMaxMenuItem], a

        self.A = 7
        # 	ld [wTopMenuItemY], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wTopMenuItemX], a

        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        # 	ld [wMenuWatchMovingOutOfBounds], a

        # 

        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, DisplayTitleScreen
        # 

        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A  #  FIGHT?
        # Jump to z, TestBattle
        # 

        # 	; DEBUG

        self.HL = wStatusFlags6
        # 	set BIT_DEBUG_MODE, [hl]

        # Jump to StartNewGameDebug
        # 

        # LABEL: DebugBattlePlayerName
        # 	db "Tom@"

        # 

        # LABEL: DebugBattleRivalName
        # 	db "Juerry@"

        # 

        # LABEL: DebugMenuOptions
        # 	db   "FIGHT"

        # 	next "DEBUG@"

        # ELSE

        return
        # ENDC

        # 

        # LABEL: TestBattle
        # .loop

        # self.GBPalNormal()
        # 

        # 	; Don't mess around with obedience.

        self.A = 1 << BIT_EARTHBADGE
        # 	ld [wObtainedBadges], a

        # 

        self.HL = wStatusFlags7
        # 	set BIT_TEST_BATTLE, [hl]

        # 

        # 	; wNumBagItems and wBagItems are not initialized here,

        # 	; and their garbage values happen to act as if EXP_ALL

        # 	; is in the bag at the end of the test battle.

        # 	; pokeyellow fixes this by initializing them with a

        # 	; list of items.

        # 

        # 	; Reset the party.

        self.HL = wPartyCount
        self.A = 0
        # 	ld [hli], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [hl], a

        # 

        # 	; Give the player a level 20 Rhydon.

        self.A = RHYDON
        # 	ld [wCurPartySpecies], a

        self.A = 20
        # 	ld [wCurEnemyLevel], a

        self.A = 0
        # 	ld [wMonDataLocation], a

        # 	ld [wCurMap], a

        # self.AddPartyMon()
        # 

        # 	; Fight against a level 20 Rhydon.

        self.A = RHYDON
        # 	ld [wCurOpponent], a

        # 

        # 	predef InitOpponent

        # 

        # 	; When the battle ends, do it all again.

        # 	; There are some graphical quirks in SGB mode.

        self.A = 1
        # 	ld [wUpdateSpritesEnabled], a

        # 	ldh [hAutoBGTransferEnabled], a

        # Jump to .loop

