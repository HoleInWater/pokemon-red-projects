class Z80_engine_link_cable_club:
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
        # ; performs the appropriate action when the player uses the gameboy on the table in the Colosseum or Trade Center

        # ; In the Colosseum, it starts a battle. In the Trade Center, it displays the trade selection screen.

        # ; Before doing either action, it swaps random numbers, trainer names and party data with the other gameboy.

        # LABEL: CableClub_DoBattleOrTrade
        self.C = 80
        # self.DelayFrames()
        # self.ClearScreen()
        # self.UpdateSprites()
        # self.LoadFontTilePatterns()
        # self.LoadHpBarAndStatusTilePatterns()
        # self.LoadTrainerInfoTextBoxTiles()
        # 	hlcoord 3, 8

        self.B = 2
        self.C = 12
        # self.CableClub_TextBoxBorder()
        # 	hlcoord 4, 10

        self.DE = PleaseWaitString
        # self.PlaceString()
        self.HL = wPlayerNumHits
        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], $50

        # 	; fall through

        # 

        # ; This is called after completing a trade.

        # LABEL: CableClub_DoBattleOrTradeAgain
        self.HL = wSerialPlayerDataBlock
        self.A = SERIAL_PREAMBLE_BYTE
        self.B = 6
        # .writePlayerDataBlockPreambleLoop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .writePlayerDataBlockPreambleLoop
        self.HL = wSerialRandomNumberListBlock
        self.A = SERIAL_PREAMBLE_BYTE
        self.B = 7
        # .writeRandomNumberListPreambleLoop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .writeRandomNumberListPreambleLoop
        self.B = 10
        # .generateRandomNumberListLoop

        # self.Random()
        # Compare A with SERIAL_PREAMBLE_BYTE  #  all the random numbers have to be less than the preamble byte
        # Jump to nc, .generateRandomNumberListLoop
        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .generateRandomNumberListLoop
        self.HL = wSerialPartyMonsPatchList
        self.A = SERIAL_PREAMBLE_BYTE
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        self.B = 0xc8
        self.A = 0
        # .zeroPlayerDataPatchListLoop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .zeroPlayerDataPatchListLoop
        self.HL = wLinkEnemyTrainerName
        self.BC = wTrainerHeaderPtr - wLinkEnemyTrainerName
        # .zeroEnemyPartyLoop

        self.A = 0
        # 	ld [hli], a

        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, .zeroEnemyPartyLoop
        self.HL = wPartyMons - 1
        self.DE = wSerialPartyMonsPatchList + 10
        self.BC = 0
        # .patchPartyMonsLoop

        self.C = (self.C + 1) & 0xFF
        self.A = self.C
        # Compare A with SERIAL_PREAMBLE_BYTE
        # Jump to z, .startPatchListPart2
        self.A = self.B
        self.A = (self.A - 1) & 0xFF  #  are we in part 2 of the patch list?
        # Jump to nz, .checkPlayerDataByte  #  jump if in part 1
        # ; if we're in part 2

        self.A = self.C
        # Compare A with (wPartyMonOT - (wPartyMons - 1)) - (SERIAL_PREAMBLE_BYTE - 1)
        # Jump to z, .finishedPatchingPlayerData
        # .checkPlayerDataByte

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with SERIAL_NO_DATA_BYTE
        # Jump to nz, .patchPartyMonsLoop
        # ; if the player data byte matches SERIAL_NO_DATA_BYTE, patch it with $FF and record the offset in the patch list

        self.A = self.C
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hl], $ff

        # Jump to .patchPartyMonsLoop
        # .startPatchListPart2

        self.A = SERIAL_PATCH_LIST_PART_TERMINATOR
        # 	ld [de], a ; end of part 1

        self.DE = (self.DE + 1) & 0xFF
        # 	lb bc, 1, 0

        # Jump to .patchPartyMonsLoop
        # .finishedPatchingPlayerData

        self.A = SERIAL_PATCH_LIST_PART_TERMINATOR
        # 	ld [de], a ; end of part 2

        # self.Serial_SyncAndExchangeNybble()
        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to nz, .skipSendingTwoZeroBytes
        # ; if using internal clock

        # ; send two zero bytes for syncing purposes?

        # self.Delay3()
        self.A = 0
        # 	ldh [hSerialSendData], a

        self.A = SC_START | SC_INTERNAL
        # 	ldh [rSC], a

        # self.DelayFrame()
        self.A = 0
        # 	ldh [hSerialSendData], a

        self.A = SC_START | SC_INTERNAL
        # 	ldh [rSC], a

        # .skipSendingTwoZeroBytes

        # self.Delay3()
        self.A = IE_SERIAL
        # 	ldh [rIE], a

        self.HL = wSerialRandomNumberListBlock
        self.DE = wSerialOtherGameboyRandomNumberListBlock
        self.BC = 0xSERIAL_RN_PREAMBLE_LENGTH + SERIAL_RNS_LENGT
        # 	vc_hook Wireless_ExchangeBytes_RNG_state_unknown_Type5

        # self.Serial_ExchangeBytes()
        self.A = SERIAL_NO_DATA_BYTE
        # 	ld [de], a

        self.HL = wSerialPlayerDataBlock
        self.DE = wSerialEnemyDataBlock
        self.BC = SERIAL_PREAMBLE_LENGTH + NAME_LENGTH + 1 + PARTY_LENGTH + 1 + (PARTYMON_STRUCT_LENGTH + NAME_LENGTH * 2) * PARTY_LENGTH + 3
        # 	vc_hook Wireless_ExchangeBytes_party_structs

        # self.Serial_ExchangeBytes()
        self.A = SERIAL_NO_DATA_BYTE
        # 	ld [de], a

        self.HL = wSerialPartyMonsPatchList
        self.DE = wSerialEnemyMonsPatchList
        self.BC = 200
        # 	vc_hook Wireless_ExchangeBytes_patch_lists

        # self.Serial_ExchangeBytes()
        self.A = IE_SERIAL | IE_TIMER | IE_VBLANK
        # 	ldh [rIE], a

        self.A = SFX_STOP_ALL_MUSIC
        # self.PlaySound()
        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to z, .skipCopyingRandomNumberList  #  the list generated by the gameboy clocking the connection is used by both gameboys
        self.HL = wSerialOtherGameboyRandomNumberListBlock
        # .findStartOfRandomNumberListLoop

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .findStartOfRandomNumberListLoop
        # Compare A with SERIAL_PREAMBLE_BYTE
        # Jump to z, .findStartOfRandomNumberListLoop
        # Compare A with SERIAL_NO_DATA_BYTE
        # Jump to z, .findStartOfRandomNumberListLoop
        self.HL = (self.HL - 1) & 0xFF
        self.DE = wLinkBattleRandomNumberList
        self.C = 10
        # .copyRandomNumberListLoop

        self.A = [hli]
        # Compare A with SERIAL_NO_DATA_BYTE
        # Jump to z, .copyRandomNumberListLoop
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .copyRandomNumberListLoop
        # .skipCopyingRandomNumberList

        self.HL = wSerialEnemyDataBlock + 3
        # .findStartOfEnemyNameLoop

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .findStartOfEnemyNameLoop
        # Compare A with SERIAL_PREAMBLE_BYTE
        # Jump to z, .findStartOfEnemyNameLoop
        # Compare A with SERIAL_NO_DATA_BYTE
        # Jump to z, .findStartOfEnemyNameLoop
        self.HL = (self.HL - 1) & 0xFF
        self.DE = wLinkEnemyTrainerName
        self.C = 0xNAME_LENGT
        # .copyEnemyNameLoop

        self.A = [hli]
        # Compare A with SERIAL_NO_DATA_BYTE
        # Jump to z, .copyEnemyNameLoop
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .copyEnemyNameLoop
        self.DE = wEnemyPartyCount
        self.BC = wTrainerHeaderPtr - wEnemyPartyCount
        # .copyEnemyPartyLoop

        self.A = [hli]
        # Compare A with SERIAL_NO_DATA_BYTE
        # Jump to z, .copyEnemyPartyLoop
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, .copyEnemyPartyLoop
        self.DE = wSerialPartyMonsPatchList
        self.HL = wPartyMons
        self.C = 2  #  patch list has 2 parts
        # .unpatchPartyMonsLoop

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        self.A = self.A & self.A
        # Jump to z, .unpatchPartyMonsLoop
        # Compare A with SERIAL_PREAMBLE_BYTE
        # Jump to z, .unpatchPartyMonsLoop
        # Compare A with SERIAL_NO_DATA_BYTE
        # Jump to z, .unpatchPartyMonsLoop
        # Compare A with SERIAL_PATCH_LIST_PART_TERMINATOR
        # Jump to z, .finishedPartyMonsPatchListPart
        # Stack operation: push hl
        # Stack operation: push bc
        self.B = 0
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = SERIAL_NO_DATA_BYTE
        # 	ld [hl], a

        # Stack operation: pop bc
        # Stack operation: pop hl
        # Jump to .unpatchPartyMonsLoop
        # .finishedPartyMonsPatchListPart

        self.HL = wPartyMons + (SERIAL_PREAMBLE_BYTE - 1)
        self.C = (self.C - 1) & 0xFF  #  is there another part?
        # Jump to nz, .unpatchPartyMonsLoop
        self.DE = wSerialEnemyMonsPatchList
        self.HL = wEnemyMons
        self.C = 2  #  patch list has 2 parts
        # .unpatchEnemyMonsLoop

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        self.A = self.A & self.A
        # Jump to z, .unpatchEnemyMonsLoop
        # Compare A with SERIAL_PREAMBLE_BYTE
        # Jump to z, .unpatchEnemyMonsLoop
        # Compare A with SERIAL_NO_DATA_BYTE
        # Jump to z, .unpatchEnemyMonsLoop
        # Compare A with SERIAL_PATCH_LIST_PART_TERMINATOR
        # Jump to z, .finishedEnemyMonsPatchListPart
        # Stack operation: push hl
        # Stack operation: push bc
        self.B = 0
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = SERIAL_NO_DATA_BYTE
        # 	ld [hl], a

        # Stack operation: pop bc
        # Stack operation: pop hl
        # Jump to .unpatchEnemyMonsLoop
        # .finishedEnemyMonsPatchListPart

        self.HL = wEnemyMons + (SERIAL_PREAMBLE_BYTE - 1)
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .unpatchEnemyMonsLoop
        self.A = LOW(wEnemyMonOT)
        # 	ld [wUnusedNamePointer], a

        self.A = HIGH(wEnemyMonOT)
        # 	ld [wUnusedNamePointer + 1], a

        self.A = 0
        # 	ld [wTradeCenterPointerTableIndex], a

        self.A = SFX_STOP_ALL_MUSIC
        # self.PlaySound()
        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        self.C = 66
        # self.z, DelayFrames()  #  delay if using internal clock
        self.A = [wLinkState]
        # Compare A with LINK_STATE_START_BATTLE
        self.A = LINK_STATE_TRADING
        # 	ld [wLinkState], a

        # Jump to nz, .trading
        self.A = LINK_STATE_BATTLING
        # 	ld [wLinkState], a

        self.A = OPP_RIVAL1
        # 	ld [wCurOpponent], a

        # self.ClearScreen()
        # self.Delay3()
        self.HL = wOptions
        # 	res BIT_BATTLE_ANIMATION, [hl]

        # 	predef InitOpponent

        # 	predef HealParty

        # Jump to ReturnToCableClubRoom
        # .trading

        self.C = BANK(Music_GameCorner)
        self.A = MUSIC_GAME_CORNER
        # self.PlayMusic()
        # Jump to CallCurrentTradeCenterFunction
        # 

        # LABEL: PleaseWaitString
        # 	db "PLEASE WAIT!@"

        # 

        # LABEL: CallCurrentTradeCenterFunction
        self.HL = TradeCenterPointerTable
        self.B = 0
        self.A = [wTradeCenterPointerTableIndex]
        # Compare A with $ff
        # Jump to z, DisplayTitleScreen
        # 	add a

        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Jump to hl
        # 

        # LABEL: TradeCenter_SelectMon
        # self.ClearScreen()
        # self.LoadTrainerInfoTextBoxTiles()
        # self.TradeCenter_DrawPartyLists()
        # self.TradeCenter_DrawCancelBox()
        self.A = 0
        self.HL = wSerialSyncAndExchangeNybbleReceiveData
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wMenuWatchMovingOutOfBounds], a

        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        # 	ld [wMenuJoypadPollCount], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wSerialExchangeNybbleSendData], a

        # Jump to .playerMonMenu
        # .enemyMonMenu

        self.A = 0
        # 	ld [wMenuWatchMovingOutOfBounds], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wWhichTradeMonSelectionMenu], a

        self.A = PAD_DOWN | PAD_LEFT | PAD_A
        # 	ld [wMenuWatchedKeys], a

        self.A = [wEnemyPartyCount]
        # 	ld [wMaxMenuItem], a

        self.A = 9
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        # .enemyMonMenu_HandleInput

        self.HL = hUILayoutFlags
        # 	set BIT_DOUBLE_SPACED_MENU, [hl]

        # self.HandleMenuInput()
        self.HL = hUILayoutFlags
        # 	res BIT_DOUBLE_SPACED_MENU, [hl]

        self.A = self.A & self.A
        # Jump to z, .getNewInput
        # 	bit B_PAD_A, a

        # Jump to z, .enemyMonMenu_ANotPressed
        # ; if A button pressed

        self.A = [wMaxMenuItem]
        self.C = self.A
        self.A = [wCurrentMenuItem]
        # Compare A with c
        # Jump to c, .displayEnemyMonStats
        self.A = [wMaxMenuItem]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wCurrentMenuItem], a

        # .displayEnemyMonStats

        self.A = INIT_ENEMYOT_LIST
        # 	ld [wInitListType], a

        # 	callfar InitList ; the list isn't used

        self.HL = wEnemyMons
        # self.TradeCenter_DisplayStats()
        # Jump to .getNewInput
        # .enemyMonMenu_ANotPressed

        # 	bit B_PAD_LEFT, a

        # Jump to z, .enemyMonMenu_LeftNotPressed
        # ; if Left pressed, switch back to the player mon menu

        self.A = 0  #  player mon menu
        # 	ld [wWhichTradeMonSelectionMenu], a

        self.A = [wMenuCursorLocation]
        self.L = self.A
        self.A = [wMenuCursorLocation + 1]
        self.H = self.A
        self.A = [wTileBehindCursor]
        # 	ld [hl], a

        self.A = [wCurrentMenuItem]
        self.B = self.A
        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        # Compare A with b
        # Jump to nc, .playerMonMenu
        # 	ld [wCurrentMenuItem], a

        # Jump to .playerMonMenu
        # .enemyMonMenu_LeftNotPressed

        # 	bit B_PAD_DOWN, a

        # Jump to z, .getNewInput
        # Jump to .selectedCancelMenuItem  #  jump if Down pressed
        # .playerMonMenu

        self.A = 0  #  player mon menu
        # 	ld [wWhichTradeMonSelectionMenu], a

        # 	ld [wMenuWatchMovingOutOfBounds], a

        self.A = PAD_DOWN | PAD_RIGHT | PAD_A
        # 	ld [wMenuWatchedKeys], a

        self.A = [wPartyCount]
        # 	ld [wMaxMenuItem], a

        self.A = 1
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        # 	hlcoord 1, 1

        # 	lb bc, 6, 1

        # self.ClearScreenArea()
        # .playerMonMenu_HandleInput

        self.HL = hUILayoutFlags
        # 	set BIT_DOUBLE_SPACED_MENU, [hl]

        # self.HandleMenuInput()
        self.HL = hUILayoutFlags
        # 	res BIT_DOUBLE_SPACED_MENU, [hl]

        self.A = self.A & self.A  #  was anything pressed?
        # Jump to nz, .playerMonMenu_SomethingPressed
        # Jump to .getNewInput
        # .playerMonMenu_SomethingPressed

        # 	bit B_PAD_A, a

        # Jump to z, .playerMonMenu_ANotPressed
        # Jump to .chosePlayerMon  #  jump if A button pressed
        # ; unreachable code

        self.A = INIT_PLAYEROT_LIST
        # 	ld [wInitListType], a

        # 	callfar InitList ; the list isn't used

        # self.TradeCenter_DisplayStats()
        # Jump to .getNewInput
        # .playerMonMenu_ANotPressed

        # 	bit B_PAD_RIGHT, a

        # Jump to z, .playerMonMenu_RightNotPressed
        # ; if Right pressed, switch to the enemy mon menu

        self.A = 0x1  #  enemy mon menu
        # 	ld [wWhichTradeMonSelectionMenu], a

        self.A = [wMenuCursorLocation]
        self.L = self.A
        self.A = [wMenuCursorLocation + 1]
        self.H = self.A
        self.A = [wTileBehindCursor]
        # 	ld [hl], a

        self.A = [wCurrentMenuItem]
        self.B = self.A
        self.A = [wEnemyPartyCount]
        self.A = (self.A - 1) & 0xFF
        # Compare A with b
        # Jump to nc, .notPastLastEnemyMon
        # ; when switching to the enemy mon menu, if the menu selection would be past the last enemy mon, select the last enemy mon

        # 	ld [wCurrentMenuItem], a

        # .notPastLastEnemyMon

        # Jump to .enemyMonMenu
        # .playerMonMenu_RightNotPressed

        # 	bit B_PAD_DOWN, a

        # Jump to z, .getNewInput
        # Jump to .selectedCancelMenuItem  #  jump if Down pressed
        # .getNewInput

        self.A = [wWhichTradeMonSelectionMenu]
        self.A = self.A & self.A
        # Jump to z, .playerMonMenu_HandleInput
        # Jump to .enemyMonMenu_HandleInput
        # .chosePlayerMon

        # self.SaveScreenTilesToBuffer1()
        # self.PlaceUnfilledArrowMenuCursor()
        self.A = [wMaxMenuItem]
        self.C = self.A
        self.A = [wCurrentMenuItem]
        # Compare A with c
        # Jump to c, .displayStatsTradeMenu
        self.A = [wMaxMenuItem]
        self.A = (self.A - 1) & 0xFF
        # .displayStatsTradeMenu

        # Stack operation: push af
        # 	hlcoord 0, 14

        self.B = 2
        self.C = 18
        # self.CableClub_TextBoxBorder()
        # 	hlcoord 2, 16

        self.DE = .statsTrade
        # self.PlaceString()
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        # 	ld [wMenuJoypadPollCount], a

        # 	ld [wMaxMenuItem], a

        self.A = 16
        # 	ld [wTopMenuItemY], a

        # .selectStatsMenuItem

        self.A = " "
        # 	ldcoord_a 11, 16

        self.A = PAD_RIGHT | PAD_B | PAD_A
        # 	ld [wMenuWatchedKeys], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        # self.HandleMenuInput()
        # 	bit B_PAD_RIGHT, a

        # Jump to nz, .selectTradeMenuItem
        # 	bit B_PAD_B, a

        # Jump to z, .displayPlayerMonStats
        # .cancelPlayerMonChoice

        # Stack operation: pop af
        # 	ld [wCurrentMenuItem], a

        # self.LoadScreenTilesFromBuffer1()
        # Jump to .playerMonMenu
        # .selectTradeMenuItem

        self.A = " "
        # 	ldcoord_a 1, 16

        self.A = PAD_LEFT | PAD_B | PAD_A
        # 	ld [wMenuWatchedKeys], a

        self.A = 11
        # 	ld [wTopMenuItemX], a

        # self.HandleMenuInput()
        # 	bit B_PAD_LEFT, a

        # Jump to nz, .selectStatsMenuItem
        # 	bit B_PAD_B, a

        # Jump to nz, .cancelPlayerMonChoice
        # Jump to .choseTrade
        # .displayPlayerMonStats

        # Stack operation: pop af
        # 	ld [wCurrentMenuItem], a

        self.A = INIT_PLAYEROT_LIST
        # 	ld [wInitListType], a

        # 	callfar InitList ; the list isn't used

        # self.TradeCenter_DisplayStats()
        # self.LoadScreenTilesFromBuffer1()
        # Jump to .playerMonMenu
        # .choseTrade

        # self.PlaceUnfilledArrowMenuCursor()
        # Stack operation: pop af
        # 	ld [wCurrentMenuItem], a

        # 	ld [wTradingWhichPlayerMon], a

        # 	ld [wSerialExchangeNybbleSendData], a

        # self.Serial_PrintWaitingTextAndSyncAndExchangeNybble()
        self.A = [wSerialSyncAndExchangeNybbleReceiveData]
        # Compare A with $f
        # Jump to z, CallCurrentTradeCenterFunction  #  go back to the beginning of the trade selection menu if the other person cancelled
        # 	ld [wTradingWhichEnemyMon], a

        # self.TradeCenter_PlaceSelectedEnemyMonMenuCursor()
        self.A = 0x1  #  TradeCenter_Trade
        # 	ld [wTradeCenterPointerTableIndex], a

        # Jump to CallCurrentTradeCenterFunction
        # .statsTrade

        # 	db "STATS     TRADE@"

        # .selectedCancelMenuItem

        self.A = [wCurrentMenuItem]
        self.B = self.A
        self.A = [wMaxMenuItem]
        # Compare A with b
        # Jump to nz, .getNewInput
        self.A = [wMenuCursorLocation]
        self.L = self.A
        self.A = [wMenuCursorLocation + 1]
        self.H = self.A
        self.A = " "
        # 	ld [hl], a

        # .cancelMenuItem_Loop

        self.A = "▶"  #  filled arrow cursor
        # 	ldcoord_a 1, 16

        # .cancelMenuItem_JoypadLoop

        # self.JoypadLowSensitivity()
        # 	ldh a, [hJoy5]

        self.A = self.A & self.A  #  pressed anything?
        # Jump to z, .cancelMenuItem_JoypadLoop
        # 	bit B_PAD_A, a

        # Jump to nz, .cancelMenuItem_APressed
        # 	bit B_PAD_UP, a

        # Jump to z, .cancelMenuItem_JoypadLoop
        # ; if Up pressed

        self.A = " "
        # 	ldcoord_a 1, 16

        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wCurrentMenuItem], a

        # Jump to .playerMonMenu
        # .cancelMenuItem_APressed

        self.A = "▷"  #  unfilled arrow cursor
        # 	ldcoord_a 1, 16

        self.A = 0xf
        # 	ld [wSerialExchangeNybbleSendData], a

        # self.Serial_PrintWaitingTextAndSyncAndExchangeNybble()
        self.A = [wSerialSyncAndExchangeNybbleReceiveData]
        # Compare A with $f  #  did the other person choose Cancel too?
        # Jump to nz, .cancelMenuItem_Loop
        # 	; fall through

        # 

        # LABEL: ReturnToCableClubRoom
        # self.GBPalWhiteOutWithDelay3()
        self.HL = wFontLoaded
        self.A = [hl]
        # Stack operation: push af
        # Stack operation: push hl
        # 	res BIT_FONT_LOADED, [hl]

        self.A = 0
        # 	ld [wStatusFlags3], a ; clears BIT_INIT_TRADE_CENTER_FACING

        self.A = (self.A - 1) & 0xFF
        # 	ld [wDestinationWarpID], a

        # self.LoadMapData()
        # 	farcall ClearVariablesOnEnterMap

        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hl], a

        # self.GBFadeInFromWhite()
        return
        # 

        # LABEL: TradeCenter_DrawCancelBox
        # 	hlcoord 11, 15

        self.A = 0x7e
        self.BC = 2 * SCREEN_WIDTH + 9
        # self.FillMemory()
        # 	hlcoord 0, 15

        self.B = 1
        self.C = 9
        # self.CableClub_TextBoxBorder()
        # 	hlcoord 2, 16

        self.DE = CancelTextString
        # Jump to PlaceString
        # 

        # LABEL: CancelTextString
        # 	db "CANCEL@"

        # 

        # LABEL: TradeCenter_PlaceSelectedEnemyMonMenuCursor
        self.A = [wSerialSyncAndExchangeNybbleReceiveData]
        # 	hlcoord 1, 9

        self.BC = 0xSCREEN_WIDT
        # self.AddNTimes()
        # 	ld [hl], "▷" ; cursor

        return
        # 

        # LABEL: TradeCenter_DisplayStats
        self.A = [wCurrentMenuItem]
        # 	ld [wWhichPokemon], a

        # 	predef StatusScreen

        # 	predef StatusScreen2

        # self.GBPalNormal()
        # self.LoadTrainerInfoTextBoxTiles()
        # self.TradeCenter_DrawPartyLists()
        # Jump to TradeCenter_DrawCancelBox
        # 

        # LABEL: TradeCenter_DrawPartyLists
        # 	hlcoord 0, 0

        self.B = 6
        self.C = 18
        # self.CableClub_TextBoxBorder()
        # 	hlcoord 0, 8

        self.B = 6
        self.C = 18
        # self.CableClub_TextBoxBorder()
        # 	hlcoord 5, 0

        self.DE = wPlayerName
        # self.PlaceString()
        # 	hlcoord 5, 8

        self.DE = wLinkEnemyTrainerName
        # self.PlaceString()
        # 	hlcoord 2, 1

        self.DE = wPartySpecies
        # self.TradeCenter_PrintPartyListNames()
        # 	hlcoord 2, 9

        self.DE = wEnemyPartySpecies
        # 	; fall through

        # 

        # LABEL: TradeCenter_PrintPartyListNames
        self.C = 0x0
        # .loop

        self.A = [de]
        # Compare A with $ff
        # 	ret z

        # 	ld [wNamedObjectIndex], a

        # Stack operation: push bc
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push hl
        self.A = self.C
        # 	ldh [hPastLeadingZeros], a

        # self.GetMonName()
        # Stack operation: pop hl
        # self.PlaceString()
        # Stack operation: pop de
        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: pop hl
        self.BC = 20
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C + 1) & 0xFF
        # Jump to .loop
        # 

        # LABEL: TradeCenter_Trade
        self.C = 100
        # self.DelayFrames()
        self.A = 0
        # 	ld [wSerialExchangeNybbleSendData + 1], a ; unnecessary

        # 	ld [wSerialExchangeNybbleReceiveData], a

        # 	ld [wMenuWatchMovingOutOfBounds], a

        # 	ld [wMenuJoypadPollCount], a

        # 	hlcoord 0, 12

        self.B = 4
        self.C = 18
        # self.CableClub_TextBoxBorder()
        self.A = [wTradingWhichPlayerMon]
        self.HL = wPartySpecies
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.HL = wNameBuffer
        self.DE = wNameOfPlayerMonToBeTraded
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.A = [wTradingWhichEnemyMon]
        self.HL = wEnemyPartySpecies
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.HL = WillBeTradedText
        # 	bccoord 1, 14

        # self.TextCommandProcessor()
        # self.SaveScreenTilesToBuffer1()
        # 	hlcoord 10, 7

        # 	lb bc, 8, 11

        self.A = TRADE_CANCEL_MENU
        # 	ld [wTwoOptionMenuID], a

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # self.LoadScreenTilesFromBuffer1()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, .tradeConfirmed
        # ; if trade cancelled

        self.A = 0x1
        # 	ld [wSerialExchangeNybbleSendData], a

        # 	hlcoord 0, 12

        self.B = 4
        self.C = 18
        # self.CableClub_TextBoxBorder()
        # 	hlcoord 1, 14

        self.DE = TradeCanceled
        # self.PlaceString()
        # self.Serial_PrintWaitingTextAndSyncAndExchangeNybble()
        # Jump to .tradeCancelled
        # .tradeConfirmed

        self.A = 0x2
        # 	ld [wSerialExchangeNybbleSendData], a

        # self.Serial_PrintWaitingTextAndSyncAndExchangeNybble()
        self.A = [wSerialSyncAndExchangeNybbleReceiveData]
        self.A = (self.A - 1) & 0xFF  #  did the other person cancel?
        # Jump to nz, .doTrade
        # ; if the other person cancelled

        # 	hlcoord 0, 12

        self.B = 4
        self.C = 18
        # self.CableClub_TextBoxBorder()
        # 	hlcoord 1, 14

        self.DE = TradeCanceled
        # self.PlaceString()
        # Jump to .tradeCancelled
        # .doTrade

        self.A = [wTradingWhichPlayerMon]
        self.HL = wPartyMonOT
        # self.SkipFixedLengthTextEntries()
        self.DE = wTradedPlayerMonOT
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wPartyMon1Species
        self.A = [wTradingWhichPlayerMon]
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.BC = wPartyMon1OTID - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        # 	ld [wTradedPlayerMonOTID], a

        self.A = [hl]
        # 	ld [wTradedPlayerMonOTID + 1], a

        self.A = [wTradingWhichEnemyMon]
        self.HL = wEnemyMonOT
        # self.SkipFixedLengthTextEntries()
        self.DE = wTradedEnemyMonOT
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wEnemyMons
        self.A = [wTradingWhichEnemyMon]
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.BC = wEnemyMon1OTID - wEnemyMon1
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        # 	ld [wTradedEnemyMonOTID], a

        self.A = [hl]
        # 	ld [wTradedEnemyMonOTID + 1], a

        self.A = [wTradingWhichPlayerMon]
        # 	ld [wWhichPokemon], a

        self.HL = wPartySpecies
        self.B = 0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wTradedPlayerMonSpecies], a

        self.A = 0
        # 	ld [wRemoveMonFromBox], a

        # self.RemovePokemon()
        self.A = [wTradingWhichEnemyMon]
        self.C = self.A
        # 	ld [wWhichPokemon], a

        self.HL = wEnemyPartySpecies
        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        # 	ld [wCurPartySpecies], a

        self.HL = wEnemyMons
        self.A = self.C
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.DE = wLoadedMon
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.CopyData()
        # self.AddEnemyMonToPlayerParty()
        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wWhichPokemon], a

        self.A = TRUE
        # 	ld [wForceEvolution], a

        self.A = [wTradingWhichEnemyMon]
        self.HL = wEnemyPartySpecies
        self.B = 0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wTradedEnemyMonSpecies], a

        self.A = 10
        # 	ld [wAudioFadeOutControl], a

        self.A = BANK(Music_SafariZone)
        # 	ld [wAudioSavedROMBank], a

        self.A = MUSIC_SAFARI_ZONE
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.C = 100
        # self.DelayFrames()
        # self.ClearScreen()
        # self.LoadHpBarAndStatusTilePatterns()
        self.A = 0
        # 	ld [wUnusedFlag], a

        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_EXTERNAL_CLOCK
        # Jump to z, .usingExternalClock
        # 	predef InternalClockTradeAnim

        # Jump to .tradeCompleted
        # .usingExternalClock

        # 	predef ExternalClockTradeAnim

        # .tradeCompleted

        # 	callfar TryEvolvingMon

        # self.ClearScreen()
        # self.LoadTrainerInfoTextBoxTiles()
        # self.Serial_PrintWaitingTextAndSyncAndExchangeNybble()
        self.C = 40
        # self.DelayFrames()
        # 	hlcoord 0, 12

        self.B = 4
        self.C = 18
        # self.CableClub_TextBoxBorder()
        # 	hlcoord 1, 14

        self.DE = TradeCompleted
        # self.PlaceString()
        # 	predef SavePartyAndDexData ; this allows reset into Pokecenter

        # 	vc_hook Trade_save_game_end

        self.C = 50
        # self.DelayFrames()
        self.A = 0
        # 	ld [wTradeCenterPointerTableIndex], a

        # Jump to CableClub_DoBattleOrTradeAgain
        # .tradeCancelled

        self.C = 100
        # self.DelayFrames()
        self.A = 0  #  TradeCenter_SelectMon
        # 	ld [wTradeCenterPointerTableIndex], a

        # Jump to CallCurrentTradeCenterFunction
        # 

        # LABEL: WillBeTradedText
        # 	text_far _WillBeTradedText

        # 	text_end

        # 

        # LABEL: TradeCompleted
        # 	db "Trade completed!@"

        # 

        # LABEL: TradeCanceled
        # 	db   "Too bad! The trade"

        # 	next "was canceled!@"

        # 

        # LABEL: TradeCenterPointerTable
        # 	dw TradeCenter_SelectMon

        # 	dw TradeCenter_Trade

        # 

        # LABEL: CableClub_Run
        self.A = [wLinkState]
        # Compare A with LINK_STATE_START_TRADE
        # Jump to z, .doBattleOrTrade
        # Compare A with LINK_STATE_START_BATTLE
        # Jump to z, .doBattleOrTrade
        # Compare A with LINK_STATE_RESET  #  this is never used
        # 	ret nz

        # 	predef EmptyFunc

        # Jump to Init
        # .doBattleOrTrade

        # self.CableClub_DoBattleOrTrade()
        self.HL = Club_GFX
        self.A = self.H
        # 	ld [wTilesetGfxPtr + 1], a

        self.A = self.L
        # 	ld [wTilesetGfxPtr], a

        self.A = BANK(Club_GFX)
        # 	ld [wTilesetBank], a

        self.HL = Club_Coll
        self.A = self.H
        # 	ld [wTilesetCollisionPtr + 1], a

        self.A = self.L
        # 	ld [wTilesetCollisionPtr], a

        self.A = 0
        # 	ld [wGrassRate], a

        self.A = (self.A + 1) & 0xFF  #  LINK_STATE_IN_CABLE_CLUB
        # 	ld [wLinkState], a

        # 	ldh [hJoy5], a

        self.A = 10
        # 	ld [wAudioFadeOutControl], a

        self.A = BANK(Music_Celadon)
        # 	ld [wAudioSavedROMBank], a

        self.A = MUSIC_CELADON
        # 	ld [wNewSoundID], a

        # Jump to PlaySound
        # 

        # LABEL: EmptyFunc
        return
        # 

        # LABEL: Diploma_TextBoxBorder
        # self.GetPredefRegisters()
        # 

        # ; b = height

        # ; c = width

        # LABEL: CableClub_TextBoxBorder
        # Stack operation: push hl
        self.A = 0x78  #  border upper left corner tile
        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF  #  border top horizontal line tile
        # self.CableClub_DrawHorizontalLine()
        self.A = (self.A + 1) & 0xFF  #  border upper right corner tile
        # 	ld [hl], a

        # Stack operation: pop hl
        self.DE = 20
        self.HL = (self.HL + DE) & 0xFF
        # .loop

        # Stack operation: push hl
        self.A = 0x7b  #  border left vertical line tile
        # 	ld [hli], a

        self.A = " "
        # self.CableClub_DrawHorizontalLine()
        # 	ld [hl], $77 ; border right vertical line tile

        # Stack operation: pop hl
        self.DE = 20
        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        self.A = 0x7c  #  border lower left corner tile
        # 	ld [hli], a

        self.A = 0x76  #  border bottom horizontal line tile
        # self.CableClub_DrawHorizontalLine()
        # 	ld [hl], $7d ; border lower right corner tile

        return
        # 

        # ; c = width

        # LABEL: CableClub_DrawHorizontalLine
        self.D = self.C
        # .loop

        # 	ld [hli], a

        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: LoadTrainerInfoTextBoxTiles
        self.DE = TrainerInfoTextBoxTileGraphics
        self.HL = vChars2 tile $76
        # 	lb bc, BANK(TrainerInfoTextBoxTileGraphics), (TrainerInfoTextBoxTileGraphicsEnd - TrainerInfoTextBoxTileGraphics) / $10

        # Jump to CopyVideoData

