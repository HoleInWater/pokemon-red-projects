class Z80_engine_menus_main_menu:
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
        # LABEL: MainMenu
        # ; Check save file

        # self.InitOptions()
        self.A = 0
        # 	ld [wOptionsInitialized], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wSaveFileStatus], a

        # self.CheckForPlayerNameInSRAM()
        # Jump to nc, .mainMenuLoop
        # 

        # 	predef TryLoadSaveFile

        # 

        # .mainMenuLoop

        self.C = 20
        # self.DelayFrames()
        self.A = 0  #  LINK_STATE_NONE
        # 	ld [wLinkState], a

        self.HL = wPartyAndBillsPCSavedMenuItem
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wDefaultMap], a

        self.HL = wStatusFlags4
        # 	res BIT_LINK_CONNECTED, [hl]

        # self.ClearScreen()
        # self.RunDefaultPaletteCommand()
        # self.LoadTextBoxTilePatterns()
        # self.LoadFontTilePatterns()
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.A = [wSaveFileStatus]
        # Compare A with 1
        # Jump to z, .noSaveFile
        # ; there's a save file

        # 	hlcoord 0, 0

        self.B = 6
        self.C = 13
        # self.TextBoxBorder()
        # 	hlcoord 2, 2

        self.DE = ContinueText
        # self.PlaceString()
        # Jump to .next2
        # .noSaveFile

        # 	hlcoord 0, 0

        self.B = 4
        self.C = 13
        # self.TextBoxBorder()
        # 	hlcoord 2, 2

        self.DE = NewGameText
        # self.PlaceString()
        # .next2

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.UpdateSprites()
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        # 	ld [wMenuJoypadPollCount], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wTopMenuItemX], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wTopMenuItemY], a

        self.A = PAD_A | PAD_B | PAD_START
        # 	ld [wMenuWatchedKeys], a

        self.A = [wSaveFileStatus]
        # 	ld [wMaxMenuItem], a

        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, DisplayTitleScreen  #  if so, go back to the title screen
        self.C = 20
        # self.DelayFrames()
        self.A = [wCurrentMenuItem]
        self.B = self.A
        self.A = [wSaveFileStatus]
        # Compare A with 2
        # Jump to z, .skipInc
        # ; If there's no save file, increment the current menu item so that the numbers

        # ; are the same whether or not there's a save file.

        self.B = (self.B + 1) & 0xFF
        # .skipInc

        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, .choseContinue
        # Compare A with 1
        # Jump to z, StartNewGame
        # self.DisplayOptionMenu()
        self.A = TRUE
        # 	ld [wOptionsInitialized], a

        # Jump to .mainMenuLoop
        # .choseContinue

        # self.DisplayContinueGameInfo()
        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        # .inputLoop

        self.A = 0
        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyReleased], a

        # 	ldh [hJoyHeld], a

        # self.Joypad()
        # 	ldh a, [hJoyHeld]

        # 	bit B_PAD_A, a

        # Jump to nz, .pressedA
        # 	bit B_PAD_B, a

        # Jump to nz, .mainMenuLoop
        # Jump to .inputLoop
        # .pressedA

        # self.GBPalWhiteOutWithDelay3()
        # self.ClearScreen()
        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerDirection], a

        self.C = 10
        # self.DelayFrames()
        self.A = [wNumHoFTeams]
        self.A = self.A & self.A
        # Jump to z, SpecialEnterMap
        self.A = [wCurMap]
        # Compare A with HALL_OF_FAME
        # Jump to nz, SpecialEnterMap
        self.A = 0
        # 	ld [wDestinationMap], a

        self.HL = wStatusFlags6
        # 	set BIT_FLY_OR_DUNGEON_WARP, [hl]

        # self.PrepareForSpecialWarp()
        # Jump to SpecialEnterMap
        # 

        # LABEL: InitOptions
        self.A = 1 << BIT_FAST_TEXT_DELAY
        # 	ld [wLetterPrintingDelayFlags], a

        self.A = TEXT_DELAY_MEDIUM
        # 	ld [wOptions], a

        return
        # 

        # LABEL: LinkMenu
        self.A = 0
        # 	ld [wLetterPrintingDelayFlags], a

        self.HL = wStatusFlags4
        # 	set BIT_LINK_CONNECTED, [hl]

        self.HL = LinkMenuEmptyText
        # self.PrintText()
        # self.SaveScreenTilesToBuffer1()
        self.HL = WhereWouldYouLikeText
        # self.PrintText()
        # 	hlcoord 5, 5

        self.B = 0x6
        self.C = 0xd
        # self.TextBoxBorder()
        # self.UpdateSprites()
        # 	hlcoord 7, 7

        self.DE = CableClubOptionsText
        # self.PlaceString()
        self.A = 0
        # 	ld [wUnusedLinkMenuByte], a

        # 	ld [wCableClubDestinationMap], a

        self.HL = wTopMenuItemY
        self.A = 7
        # 	ld [hli], a

        # 	ASSERT wTopMenuItemY + 1 == wTopMenuItemX

        self.A = 6
        # 	ld [hli], a

        # 	ASSERT wTopMenuItemX + 1 == wCurrentMenuItem

        self.A = 0
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        # 	ASSERT wCurrentMenuItem + 2 == wMaxMenuItem

        self.A = 2
        # 	ld [hli], a

        # 	ASSERT wMaxMenuItem + 1 == wMenuWatchedKeys

        # 	ASSERT 2 + 1 == PAD_A | PAD_B

        self.A = (self.A + 1) & 0xFF
        # 	ld [hli], a

        # 	ASSERT wMenuWatchedKeys + 1 == wLastMenuItem

        self.A = 0
        # 	ld [hl], a

        # .waitForInputLoop

        # self.HandleMenuInput()
        self.A = self.A & PAD_A | PAD_B
        # 	add a

        # 	add a

        self.B = self.A
        self.A = [wCurrentMenuItem]
        # 	add b

        # 	add $d0

        # 	ld [wLinkMenuSelectionSendBuffer], a

        # 	ld [wLinkMenuSelectionSendBuffer + 1], a

        # .exchangeMenuSelectionLoop

        # self.Serial_ExchangeLinkMenuSelection()
        self.A = [wLinkMenuSelectionReceiveBuffer]
        self.B = self.A
        self.A = self.A & $F0
        # Compare A with $d0
        # Jump to z, .checkEnemyMenuSelection
        self.A = [wLinkMenuSelectionReceiveBuffer + 1]
        self.B = self.A
        self.A = self.A & $F0
        # Compare A with $d0
        # Jump to nz, .exchangeMenuSelectionLoop
        # .checkEnemyMenuSelection

        self.A = self.B
        self.A = self.A & $C  #  did the enemy press A or B?
        # Jump to nz, .enemyPressedAOrB
        # ; the enemy didn't press A or B

        self.A = [wLinkMenuSelectionSendBuffer]
        self.A = self.A & $C  #  did the player press A or B?
        # Jump to z, .waitForInputLoop  #  if neither the player nor the enemy pressed A or B, try again
        # Jump to .doneChoosingMenuSelection  #  if the player pressed A or B but the enemy didn't, use the player's selection
        # .enemyPressedAOrB

        self.A = [wLinkMenuSelectionSendBuffer]
        self.A = self.A & $C  #  did the player press A or B?
        # Jump to z, .useEnemyMenuSelection  #  if the enemy pressed A or B but the player didn't, use the enemy's selection
        # ; the enemy and the player both pressed A or B

        # ; The gameboy that is clocking the connection wins.

        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to z, .doneChoosingMenuSelection
        # .useEnemyMenuSelection

        self.A = self.B
        # 	ld [wLinkMenuSelectionSendBuffer], a

        self.A = self.A & $3
        # 	ld [wCurrentMenuItem], a

        # .doneChoosingMenuSelection

        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # Jump to nz, .skipStartingTransfer
        # self.DelayFrame()
        # self.DelayFrame()
        self.A = SC_START | SC_INTERNAL
        # 	ldh [rSC], a

        # .skipStartingTransfer

        self.B = " "
        self.C = " "
        self.D = "▷"
        self.A = [wLinkMenuSelectionSendBuffer]
        self.A = self.A & PAD_B << 2  #  was B button pressed?
        # Jump to nz, .updateCursorPosition
        # ; A button was pressed

        self.A = [wCurrentMenuItem]
        # Compare A with $2
        # Jump to z, .updateCursorPosition
        self.C = self.D
        self.D = self.B
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .updateCursorPosition
        self.B = self.C
        self.C = self.D
        # .updateCursorPosition

        self.A = self.B
        # 	ldcoord_a 6, 7

        self.A = self.C
        # 	ldcoord_a 6, 9

        self.A = self.D
        # 	ldcoord_a 6, 11

        self.C = 40
        # self.DelayFrames()
        # self.LoadScreenTilesFromBuffer1()
        self.A = [wLinkMenuSelectionSendBuffer]
        self.A = self.A & PAD_B << 2  #  was B button pressed?
        # Jump to nz, .choseCancel  #  cancel if B pressed
        self.A = [wCurrentMenuItem]
        # Compare A with $2
        # Jump to z, .choseCancel
        self.A = 0
        # 	ld [wWalkBikeSurfState], a ; start walking

        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        self.A = COLOSSEUM
        # Jump to nz, .next
        self.A = TRADE_CENTER
        # .next

        # 	ld [wCableClubDestinationMap], a

        self.HL = PleaseWaitText
        # self.PrintText()
        self.C = 50
        # self.DelayFrames()
        self.HL = wStatusFlags6
        # 	res BIT_DEBUG_MODE, [hl]

        self.A = [wDefaultMap]
        # 	ld [wDestinationMap], a

        # self.PrepareForSpecialWarp()
        self.C = 20
        # self.DelayFrames()
        self.A = 0
        # 	ld [wMenuJoypadPollCount], a

        # 	ld [wSerialExchangeNybbleSendData], a

        self.A = (self.A + 1) & 0xFF  #  LINK_STATE_IN_CABLE_CLUB
        # 	ld [wLinkState], a

        # 	ld [wEnteringCableClub], a

        # Jump to SpecialEnterMap
        # .choseCancel

        self.A = 0
        # 	ld [wMenuJoypadPollCount], a

        # 	vc_hook Wireless_net_stop

        # self.Delay3()
        # self.CloseLinkConnection()
        self.HL = LinkCanceledText
        # 	vc_hook Wireless_net_end

        # self.PrintText()
        self.HL = wStatusFlags4
        # 	res BIT_LINK_CONNECTED, [hl]

        return
        # 

        # LABEL: WhereWouldYouLikeText
        # 	text_far _WhereWouldYouLikeText

        # 	text_end

        # 

        # LABEL: PleaseWaitText
        # 	text_far _PleaseWaitText

        # 	text_end

        # 

        # LABEL: LinkCanceledText
        # 	text_far _LinkCanceledText

        # 	text_end

        # 

        # LABEL: StartNewGame
        self.HL = wStatusFlags6
        # 	; Ensure debug mode is not used when starting a regular new game.

        # 	; Debug mode persists in saved games for both debug and non-debug builds, and is

        # 	; only reset here by the main menu.

        # 	res BIT_DEBUG_MODE, [hl]

        # 	; fallthrough

        # LABEL: StartNewGameDebug
        # self.OakSpeech()
        self.C = 20
        # self.DelayFrames()
        # 

        # ; enter map after using a special warp or loading the game from the main menu

        # LABEL: SpecialEnterMap:
        self.A = 0
        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyHeld], a

        # 	ldh [hJoy5], a

        # 	ld [wCableClubDestinationMap], a

        self.HL = wStatusFlags6
        # 	set BIT_GAME_TIMER_COUNTING, [hl]

        # self.ResetPlayerSpriteData()
        self.C = 20
        # self.DelayFrames()
        self.A = [wEnteringCableClub]
        self.A = self.A & self.A
        # 	ret nz

        # Jump to EnterMap
        # 

        # LABEL: ContinueText
        # 	db "CONTINUE"

        # 	next ""

        # 	; fallthrough

        # 

        # LABEL: NewGameText
        # 	db   "NEW GAME"

        # 	next "OPTION@"

        # 

        # LABEL: CableClubOptionsText
        # 	db   "TRADE CENTER"

        # 	next "COLOSSEUM"

        # 	next "CANCEL@"

        # 

        # LABEL: DisplayContinueGameInfo
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	hlcoord 4, 7

        self.B = 8
        self.C = 14
        # self.TextBoxBorder()
        # 	hlcoord 5, 9

        self.DE = SaveScreenInfoText
        # self.PlaceString()
        # 	hlcoord 12, 9

        self.DE = wPlayerName
        # self.PlaceString()
        # 	hlcoord 17, 11

        # self.PrintNumBadges()
        # 	hlcoord 16, 13

        # self.PrintNumOwnedMons()
        # 	hlcoord 13, 15

        # self.PrintPlayTime()
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        self.C = 30
        # Jump to DelayFrames
        # 

        # LABEL: PrintSaveScreenText
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	hlcoord 4, 0

        self.B = 0x8
        self.C = 0xe
        # self.TextBoxBorder()
        # self.LoadTextBoxTilePatterns()
        # self.UpdateSprites()
        # 	hlcoord 5, 2

        self.DE = SaveScreenInfoText
        # self.PlaceString()
        # 	hlcoord 12, 2

        self.DE = wPlayerName
        # self.PlaceString()
        # 	hlcoord 17, 4

        # self.PrintNumBadges()
        # 	hlcoord 16, 6

        # self.PrintNumOwnedMons()
        # 	hlcoord 13, 8

        # self.PrintPlayTime()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.C = 30
        # Jump to DelayFrames
        # 

        # LABEL: PrintNumBadges
        # Stack operation: push hl
        self.HL = wObtainedBadges
        self.B = 0x1
        # self.CountSetBits()
        # Stack operation: pop hl
        self.DE = wNumSetBits
        # 	lb bc, 1, 2

        # Jump to PrintNumber
        # 

        # LABEL: PrintNumOwnedMons
        # Stack operation: push hl
        self.HL = wPokedexOwned
        self.B = wPokedexOwnedEnd - wPokedexOwned
        # self.CountSetBits()
        # Stack operation: pop hl
        self.DE = wNumSetBits
        # 	lb bc, 1, 3

        # Jump to PrintNumber
        # 

        # LABEL: PrintPlayTime
        self.DE = wPlayTimeHours
        # 	lb bc, 1, 3

        # self.PrintNumber()
        # 	ld [hl], $6d

        self.HL = (self.HL + 1) & 0xFF
        self.DE = wPlayTimeMinutes
        # 	lb bc, LEADING_ZEROES | 1, 2

        # Jump to PrintNumber
        # 

        # LABEL: SaveScreenInfoText
        # 	db   "PLAYER"

        # 	next "BADGES    "

        # 	next "#DEX    "

        # 	next "TIME@"

        # 

        # LABEL: DisplayOptionMenu
        # 	hlcoord 0, 0

        self.B = 3
        self.C = 18
        # self.TextBoxBorder()
        # 	hlcoord 0, 5

        self.B = 3
        self.C = 18
        # self.TextBoxBorder()
        # 	hlcoord 0, 10

        self.B = 3
        self.C = 18
        # self.TextBoxBorder()
        # 	hlcoord 1, 1

        self.DE = TextSpeedOptionText
        # self.PlaceString()
        # 	hlcoord 1, 6

        self.DE = BattleAnimationOptionText
        # self.PlaceString()
        # 	hlcoord 1, 11

        self.DE = BattleStyleOptionText
        # self.PlaceString()
        # 	hlcoord 2, 16

        self.DE = OptionMenuCancelText
        # self.PlaceString()
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        # 	ASSERT BIT_FAST_TEXT_DELAY == 0

        self.A = (self.A + 1) & 0xFF  #  1 << BIT_FAST_TEXT_DELAY
        # 	ld [wLetterPrintingDelayFlags], a

        # 	ld [wOptionsCancelCursorX], a

        self.A = 3  #  text speed cursor Y coordinate
        # 	ld [wTopMenuItemY], a

        # self.SetCursorPositionsFromOptions()
        self.A = [wOptionsTextSpeedCursorX]  #  text speed cursor X coordinate
        # 	ld [wTopMenuItemX], a

        self.A = 0x01
        # 	ldh [hAutoBGTransferEnabled], a ; enable auto background transfer

        # self.Delay3()
        # .loop

        # self.PlaceMenuCursor()
        # self.SetOptionsFromCursorPositions()
        # .getJoypadStateLoop

        # self.JoypadLowSensitivity()
        # 	ldh a, [hJoy5]

        self.B = self.A
        self.A = self.A & ~PAD_SELECT  #  any key besides select pressed?
        # Jump to z, .getJoypadStateLoop
        # 	bit B_PAD_B, b

        # Jump to nz, .exitMenu
        # 	bit B_PAD_START, b

        # Jump to nz, .exitMenu
        # 	bit B_PAD_A, b

        # Jump to z, .checkDirectionKeys
        self.A = [wTopMenuItemY]
        # Compare A with 16  #  is the cursor on Cancel?
        # Jump to nz, .loop
        # .exitMenu

        self.A = SFX_PRESS_AB
        # self.PlaySound()
        return
        # .eraseOldMenuCursor

        # 	ld [wTopMenuItemX], a

        # self.EraseMenuCursor()
        # Jump to .loop
        # .checkDirectionKeys

        self.A = [wTopMenuItemY]
        # 	bit B_PAD_DOWN, b

        # Jump to nz, .downPressed
        # 	bit B_PAD_UP, b

        # Jump to nz, .upPressed
        # Compare A with 8  #  cursor in Battle Animation section?
        # Jump to z, .cursorInBattleAnimation
        # Compare A with 13  #  cursor in Battle Style section?
        # Jump to z, .cursorInBattleStyle
        # Compare A with 16  #  cursor on Cancel?
        # Jump to z, .loop
        # .cursorInTextSpeed

        # 	bit B_PAD_LEFT, b

        # Jump to nz, .pressedLeftInTextSpeed
        # Jump to .pressedRightInTextSpeed
        # .downPressed

        # Compare A with 16
        self.B = -13
        self.HL = wOptionsTextSpeedCursorX
        # Jump to z, .updateMenuVariables
        self.B = 5
        # Compare A with 3
        self.HL = (self.HL + 1) & 0xFF
        # Jump to z, .updateMenuVariables
        # Compare A with 8
        self.HL = (self.HL + 1) & 0xFF
        # Jump to z, .updateMenuVariables
        self.B = 3
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .updateMenuVariables
        # .upPressed

        # Compare A with 8
        self.B = -5
        self.HL = wOptionsTextSpeedCursorX
        # Jump to z, .updateMenuVariables
        # Compare A with 13
        self.HL = (self.HL + 1) & 0xFF
        # Jump to z, .updateMenuVariables
        # Compare A with 16
        self.B = -3
        self.HL = (self.HL + 1) & 0xFF
        # Jump to z, .updateMenuVariables
        self.B = 13
        self.HL = (self.HL + 1) & 0xFF
        # .updateMenuVariables

        # 	add b

        # 	ld [wTopMenuItemY], a

        self.A = [hl]
        # 	ld [wTopMenuItemX], a

        # self.PlaceUnfilledArrowMenuCursor()
        # Jump to .loop
        # .cursorInBattleAnimation

        self.A = [wOptionsBattleAnimCursorX]  #  battle animation cursor X coordinate
        # 	xor 1 ^ 10 ; toggle between 1 and 10

        # 	ld [wOptionsBattleAnimCursorX], a

        # Jump to .eraseOldMenuCursor
        # .cursorInBattleStyle

        self.A = [wOptionsBattleStyleCursorX]  #  battle style cursor X coordinate
        # 	xor 1 ^ 10 ; toggle between 1 and 10

        # 	ld [wOptionsBattleStyleCursorX], a

        # Jump to .eraseOldMenuCursor
        # .pressedLeftInTextSpeed

        self.A = [wOptionsTextSpeedCursorX]  #  text speed cursor X coordinate
        # Compare A with 1
        # Jump to z, .updateTextSpeedXCoord
        # Compare A with 7
        # Jump to nz, .fromSlowToMedium
        self.A = (self.A - 6) & 0xFF
        # Jump to .updateTextSpeedXCoord
        # .fromSlowToMedium

        self.A = (self.A - 7) & 0xFF
        # Jump to .updateTextSpeedXCoord
        # .pressedRightInTextSpeed

        self.A = [wOptionsTextSpeedCursorX]  #  text speed cursor X coordinate
        # Compare A with 14
        # Jump to z, .updateTextSpeedXCoord
        # Compare A with 7
        # Jump to nz, .fromFastToMedium
        # 	add 7

        # Jump to .updateTextSpeedXCoord
        # .fromFastToMedium

        # 	add 6

        # .updateTextSpeedXCoord

        # 	ld [wOptionsTextSpeedCursorX], a ; text speed cursor X coordinate

        # Jump to .eraseOldMenuCursor
        # 

        # LABEL: TextSpeedOptionText
        # 	db   "TEXT SPEED"

        # 	next " FAST  MEDIUM SLOW@"

        # 

        # LABEL: BattleAnimationOptionText
        # 	db   "BATTLE ANIMATION"

        # 	next " ON       OFF@"

        # 

        # LABEL: BattleStyleOptionText
        # 	db   "BATTLE STYLE"

        # 	next " SHIFT    SET@"

        # 

        # LABEL: OptionMenuCancelText
        # 	db "CANCEL@"

        # 

        # ; sets the options variable according to the current placement of the menu cursors in the options menu

        # LABEL: SetOptionsFromCursorPositions
        self.HL = TextSpeedOptionData
        self.A = [wOptionsTextSpeedCursorX]  #  text speed cursor X coordinate
        self.C = self.A
        # .loop

        self.A = [hli]
        # Compare A with c
        # Jump to z, .textSpeedMatchFound
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .textSpeedMatchFound

        self.A = [hl]
        self.D = self.A
        self.A = [wOptionsBattleAnimCursorX]  #  battle animation cursor X coordinate
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .battleAnimationOn
        # .battleAnimationOff

        # 	set BIT_BATTLE_ANIMATION, d

        # Jump to .checkBattleStyle
        # .battleAnimationOn

        # 	res BIT_BATTLE_ANIMATION, d

        # .checkBattleStyle

        self.A = [wOptionsBattleStyleCursorX]  #  battle style cursor X coordinate
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .battleStyleShift
        # .battleStyleSet

        # 	set BIT_BATTLE_SHIFT, d

        # Jump to .storeOptions
        # .battleStyleShift

        # 	res BIT_BATTLE_SHIFT, d

        # .storeOptions

        self.A = self.D
        # 	ld [wOptions], a

        return
        # 

        # ; reads the options variable and places menu cursors in the correct positions within the options menu

        # LABEL: SetCursorPositionsFromOptions
        self.HL = TextSpeedOptionData + 1
        self.A = [wOptions]
        self.C = self.A
        self.A = self.A & $3F
        # Stack operation: push bc
        self.DE = 2
        # self.IsInArray()
        # Stack operation: pop bc
        self.HL = (self.HL - 1) & 0xFF
        self.A = [hl]
        # 	ld [wOptionsTextSpeedCursorX], a ; text speed cursor X coordinate

        # 	hlcoord 0, 3

        # self..placeUnfilledRightArrow()
        # 	sla c

        self.A = 1  #  On
        # Jump to nc, .storeBattleAnimationCursorX
        self.A = 10  #  Off
        # .storeBattleAnimationCursorX

        # 	ld [wOptionsBattleAnimCursorX], a ; battle animation cursor X coordinate

        # 	hlcoord 0, 8

        # self..placeUnfilledRightArrow()
        # 	sla c

        self.A = 1
        # Jump to nc, .storeBattleStyleCursorX
        self.A = 10
        # .storeBattleStyleCursorX

        # 	ld [wOptionsBattleStyleCursorX], a ; battle style cursor X coordinate

        # 	hlcoord 0, 13

        # self..placeUnfilledRightArrow()
        # ; cursor in front of Cancel

        # 	hlcoord 0, 16

        self.A = 1
        # .placeUnfilledRightArrow

        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], "▷"

        return
        # 

        # ; table that indicates how the 3 text speed options affect frame delays

        # ; Format:

        # ; 00: X coordinate of menu cursor

        # ; 01: delay after printing a letter (in frames)

        # LABEL: TextSpeedOptionData
        # 	db 14, TEXT_DELAY_SLOW

        # 	db  7, TEXT_DELAY_MEDIUM

        # 	db  1, TEXT_DELAY_FAST

        # 	db  7, -1 ; end (default X coordinate)

        # 

        # LABEL: CheckForPlayerNameInSRAM
        # ; Check if the player name data in SRAM has a string terminator character

        # ; (indicating that a name may have been saved there) and return whether it does

        # ; in carry.

        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = BMODE_ADVANCED
        # 	ld [rBMODE], a

        # 	ASSERT BANK(sPlayerName) == BMODE_ADVANCED

        # 	ld [rRAMB], a

        self.B = 0xNAME_LENGT
        self.HL = sPlayerName
        # .loop

        self.A = [hli]
        # Compare A with "@"
        # Jump to z, .found
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # ; not found

        self.A = 0
        # 	ld [rRAMG], a

        # 	ld [rBMODE], a

        self.A = self.A & self.A
        return
        # .found

        self.A = 0
        # 	ld [rRAMG], a

        # 	ld [rBMODE], a

        # 	scf

        return

