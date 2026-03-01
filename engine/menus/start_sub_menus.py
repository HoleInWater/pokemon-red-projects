class Z80_engine_menus_start_sub_menus:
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
        # LABEL: StartMenu_Pokedex:
        # 	predef ShowPokedexMenu

        # self.LoadScreenTilesFromBuffer2()
        # self.Delay3()
        # self.LoadGBPal()
        # self.UpdateSprites()
        # Jump to RedisplayStartMenu
        # 

        # LABEL: StartMenu_Pokemon:
        self.A = [wPartyCount]
        self.A = self.A & self.A
        # Jump to z, RedisplayStartMenu
        self.A = 0
        # 	ld [wMenuItemToSwap], a

        # 	ld [wPartyMenuTypeOrMessageID], a

        # 	ld [wUpdateSpritesEnabled], a

        # self.DisplayPartyMenu()
        # Jump to .checkIfPokemonChosen
        # .loop

        self.A = 0
        # 	ld [wMenuItemToSwap], a

        # 	ld [wPartyMenuTypeOrMessageID], a

        # self.GoBackToPartyMenu()
        # .checkIfPokemonChosen

        # Jump to nc, .chosePokemon
        # .exitMenu

        # self.GBPalWhiteOutWithDelay3()
        # self.RestoreScreenTilesAndReloadTilePatterns()
        # self.LoadGBPal()
        # Jump to RedisplayStartMenu
        # .chosePokemon

        # self.SaveScreenTilesToBuffer1()
        self.A = FIELD_MOVE_MON_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  display pokemon menu options
        self.HL = wFieldMoves
        # 	lb bc, 2, 12 ; max menu item ID, top menu item Y

        self.E = 5
        # .adjustMenuVariablesLoop

        self.E = (self.E - 1) & 0xFF
        # Jump to z, .storeMenuVariables
        self.A = [hli]
        self.A = self.A & self.A  #  end of field moves?
        # Jump to z, .storeMenuVariables
        self.B = (self.B + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to .adjustMenuVariablesLoop
        # .storeMenuVariables

        self.HL = wTopMenuItemY
        self.A = self.C
        # 	ld [hli], a ; top menu item Y

        # 	ldh a, [hFieldMoveMonMenuTopMenuItemX]

        # 	ld [hli], a ; top menu item X

        self.A = 0
        # 	ld [hli], a ; current menu item ID

        self.HL = (self.HL + 1) & 0xFF
        self.A = self.B
        # 	ld [hli], a ; max menu item ID

        self.A = PAD_A | PAD_B
        # 	ld [hli], a ; menu watched keys

        self.A = 0
        # 	ld [hl], a

        # self.HandleMenuInput()
        # Stack operation: push af
        # self.LoadScreenTilesFromBuffer1()
        # Stack operation: pop af
        # 	bit B_PAD_B, a

        # Jump to nz, .loop
        # ; if the B button wasn't pressed

        self.A = [wMaxMenuItem]
        self.B = self.A
        self.A = [wCurrentMenuItem]  #  menu selection
        # Compare A with b
        # Jump to z, .exitMenu  #  if the player chose Cancel
        self.B = (self.B - 1) & 0xFF
        # Compare A with b
        # Jump to z, .choseSwitch
        self.B = (self.B - 1) & 0xFF
        # Compare A with b
        # Jump to z, .choseStats
        self.C = self.A
        self.B = 0
        self.HL = wFieldMoves
        self.HL = (self.HL + BC) & 0xFF
        # Jump to .choseOutOfBattleMove
        # .choseSwitch

        self.A = [wPartyCount]
        # Compare A with 2  #  is there more than one pokemon in the party?
        # Jump to c, StartMenu_Pokemon  #  if not, no switching
        # self.SwitchPartyMon_InitVarOrSwapData()  #  init [wMenuItemToSwap]
        self.A = SWAP_MONS_PARTY_MENU
        # 	ld [wPartyMenuTypeOrMessageID], a

        # self.GoBackToPartyMenu()
        # Jump to .checkIfPokemonChosen
        # .choseStats

        # self.ClearSprites()
        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # 	predef StatusScreen

        # 	predef StatusScreen2

        # self.ReloadMapData()
        # Jump to StartMenu_Pokemon
        # .choseOutOfBattleMove

        # Stack operation: push hl
        self.A = [wWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        # Stack operation: pop hl
        self.A = [hl]
        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.B = 0
        self.C = self.A
        self.HL = .outOfBattleMovePointers
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.A = [wObtainedBadges]
        # Jump to hl
        # .outOfBattleMovePointers

        # 	dw .cut

        # 	dw .fly

        # 	dw .surf

        # 	dw .surf

        # 	dw .strength

        # 	dw .flash

        # 	dw .dig

        # 	dw .teleport

        # 	dw .softboiled

        # .fly

        # 	bit BIT_THUNDERBADGE, a

        # Jump to z, .newBadgeRequired
        # self.CheckIfInOutsideMap()
        # Jump to z, .canFly
        self.A = [wWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        self.HL = .cannotFlyHereText
        # self.PrintText()
        # Jump to .loop
        # .canFly

        # self.ChooseFlyDestination()
        self.A = [wStatusFlags6]
        # 	bit BIT_FLY_WARP, a

        # Jump to nz, .goBackToMap
        # self.LoadFontTilePatterns()
        self.HL = wStatusFlags4
        # 	set BIT_UNKNOWN_4_1, [hl]

        # Jump to StartMenu_Pokemon
        # .cut

        # 	bit BIT_CASCADEBADGE, a

        # Jump to z, .newBadgeRequired
        # 	predef UsedCut

        self.A = [wActionResultOrTookBattleTurn]
        self.A = self.A & self.A
        # Jump to z, .loop
        # Jump to CloseTextDisplay
        # .surf

        # 	bit BIT_SOULBADGE, a

        # Jump to z, .newBadgeRequired
        # 	farcall IsSurfingAllowed

        self.HL = wStatusFlags1
        # 	bit BIT_SURF_ALLOWED, [hl]

        # 	res BIT_SURF_ALLOWED, [hl]

        # Jump to z, .loop
        self.A = SURFBOARD
        # 	ld [wCurItem], a

        # 	ld [wPseudoItemID], a

        # self.UseItem()
        self.A = [wActionResultOrTookBattleTurn]
        self.A = self.A & self.A
        # Jump to z, .loop
        # self.GBPalWhiteOutWithDelay3()
        # Jump to .goBackToMap
        # .strength

        # 	bit BIT_RAINBOWBADGE, a

        # Jump to z, .newBadgeRequired
        # 	predef PrintStrengthText

        # self.GBPalWhiteOutWithDelay3()
        # Jump to .goBackToMap
        # .flash

        # 	bit BIT_BOULDERBADGE, a

        # Jump to z, .newBadgeRequired
        self.A = 0
        # 	ld [wMapPalOffset], a

        self.HL = .flashLightsAreaText
        # self.PrintText()
        # self.GBPalWhiteOutWithDelay3()
        # Jump to .goBackToMap
        # .flashLightsAreaText

        # 	text_far _FlashLightsAreaText

        # 	text_end

        # .dig

        self.A = ESCAPE_ROPE
        # 	ld [wCurItem], a

        # 	ld [wPseudoItemID], a

        # self.UseItem()
        self.A = [wActionResultOrTookBattleTurn]
        self.A = self.A & self.A
        # Jump to z, .loop
        # self.GBPalWhiteOutWithDelay3()
        # Jump to .goBackToMap
        # .teleport

        # self.CheckIfInOutsideMap()
        # Jump to z, .canTeleport
        self.A = [wWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        self.HL = .cannotUseTeleportNowText
        # self.PrintText()
        # Jump to .loop
        # .canTeleport

        self.HL = .warpToLastPokemonCenterText
        # self.PrintText()
        self.HL = wStatusFlags6
        # 	set BIT_FLY_WARP, [hl]

        # 	set BIT_ESCAPE_WARP, [hl]

        self.HL = wStatusFlags4
        # 	set BIT_UNKNOWN_4_1, [hl]

        # 	res BIT_NO_BATTLES, [hl]

        self.C = 60
        # self.DelayFrames()
        # self.GBPalWhiteOutWithDelay3()
        # Jump to .goBackToMap
        # .warpToLastPokemonCenterText

        # 	text_far _WarpToLastPokemonCenterText

        # 	text_end

        # .cannotUseTeleportNowText

        # 	text_far _CannotUseTeleportNowText

        # 	text_end

        # .cannotFlyHereText

        # 	text_far _CannotFlyHereText

        # 	text_end

        # .softboiled

        self.HL = wPartyMon1MaxHP
        self.A = [wWhichPokemon]
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.A = [hli]
        # 	ldh [hDividend], a

        self.A = [hl]
        # 	ldh [hDividend + 1], a

        self.A = 5
        # 	ldh [hDivisor], a

        self.B = 2  #  number of bytes
        # self.Divide()
        self.BC = wPartyMon1HP - wPartyMon1MaxHP
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hld]
        self.B = self.A
        # 	ldh a, [hQuotient + 3]

        self.A = (self.A - self.B) & 0xFF
        self.B = [hl]
        # 	ldh a, [hQuotient + 2]

        # 	sbc b

        # Jump to nc, .notHealthyEnough
        self.A = [wPartyAndBillsPCSavedMenuItem]
        # Stack operation: push af
        self.A = POTION
        # 	ld [wCurItem], a

        # 	ld [wPseudoItemID], a

        # self.UseItem()
        # Stack operation: pop af
        # 	ld [wPartyAndBillsPCSavedMenuItem], a

        # Jump to .loop
        # .notHealthyEnough ; if current HP is less than 1/5 of max HP

        self.HL = .notHealthyEnoughText
        # self.PrintText()
        # Jump to .loop
        # .notHealthyEnoughText

        # 	text_far _NotHealthyEnoughText

        # 	text_end

        # .goBackToMap

        # self.RestoreScreenTilesAndReloadTilePatterns()
        # Jump to CloseTextDisplay
        # .newBadgeRequired

        self.HL = .newBadgeRequiredText
        # self.PrintText()
        # Jump to .loop
        # .newBadgeRequiredText

        # 	text_far _NewBadgeRequiredText

        # 	text_end

        # 

        # ; writes a blank tile to all possible menu cursor positions on the party menu

        # LABEL: ErasePartyMenuCursors:
        # 	hlcoord 0, 1

        self.BC = 0x2 * SCREEN_WIDT  #  menu cursor positions are 2 rows apart
        self.A = 6  #  6 menu cursor positions
        # .loop

        # 	ld [hl], " "

        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: ItemMenuLoop
        # self.LoadScreenTilesFromBuffer2DisableBGTransfer()
        # self.RunDefaultPaletteCommand()
        # 

        # LABEL: StartMenu_Item:
        self.A = [wLinkState]
        self.A = (self.A - 1) & 0xFF  #  is the player in the Colosseum or Trade Centre?
        # Jump to nz, .notInCableClubRoom
        self.HL = CannotUseItemsHereText
        # self.PrintText()
        # Jump to .exitMenu
        # .notInCableClubRoom

        self.BC = wNumBagItems
        self.HL = wListPointer
        self.A = self.C
        # 	ld [hli], a

        # 	ld [hl], b ; store item bag pointer in wListPointer (for DisplayListMenuID)

        self.A = 0
        # 	ld [wPrintItemPrices], a

        self.A = ITEMLISTMENU
        # 	ld [wListMenuID], a

        self.A = [wBagSavedMenuItem]
        # 	ld [wCurrentMenuItem], a

        # self.DisplayListMenuID()
        self.A = [wCurrentMenuItem]
        # 	ld [wBagSavedMenuItem], a

        # Jump to nc, .choseItem
        # .exitMenu

        # self.LoadScreenTilesFromBuffer2()
        # self.LoadTextBoxTilePatterns()
        # self.UpdateSprites()
        # Jump to RedisplayStartMenu
        # .choseItem

        # ; erase menu cursor (blank each tile in front of an item name)

        self.A = " "
        # 	ldcoord_a 5, 4

        # 	ldcoord_a 5, 6

        # 	ldcoord_a 5, 8

        # 	ldcoord_a 5, 10

        # self.PlaceUnfilledArrowMenuCursor()
        self.A = 0
        # 	ld [wMenuItemToSwap], a

        self.A = [wCurItem]
        # Compare A with BICYCLE
        # Jump to z, .useOrTossItem
        # .notBicycle1

        self.A = USE_TOSS_MENU_TEMPLATE
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.HL = wTopMenuItemY
        self.A = 11
        # 	ld [hli], a ; top menu item Y

        self.A = 14
        # 	ld [hli], a ; top menu item X

        self.A = 0
        # 	ld [hli], a ; current menu item ID

        self.HL = (self.HL + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF  #  a = 1
        # 	ld [hli], a ; max menu item ID

        self.A = PAD_A | PAD_B
        # 	ld [hli], a ; menu watched keys

        self.A = 0
        # 	ld [hl], a ; old menu item id

        # self.HandleMenuInput()
        # self.PlaceUnfilledArrowMenuCursor()
        # 	bit B_PAD_B, a

        # Jump to z, .useOrTossItem
        # Jump to ItemMenuLoop
        # .useOrTossItem

        self.A = [wCurItem]
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # self.CopyToStringBuffer()
        self.A = [wCurItem]
        # Compare A with BICYCLE
        # Jump to nz, .notBicycle2
        self.A = [wStatusFlags6]
        # 	bit BIT_ALWAYS_ON_BIKE, a

        # Jump to z, .useItem_closeMenu
        self.HL = CannotGetOffHereText
        # self.PrintText()
        # Jump to ItemMenuLoop
        # .notBicycle2

        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .tossItem
        # ; use item

        # 	ld [wPseudoItemID], a ; a must be 0 due to above conditional jump

        self.A = [wCurItem]
        # Compare A with HM01
        # Jump to nc, .useItem_partyMenu
        self.HL = UsableItems_CloseMenu
        self.DE = 1
        # self.IsInArray()
        # Jump to c, .useItem_closeMenu
        self.A = [wCurItem]
        self.HL = UsableItems_PartyMenu
        self.DE = 1
        # self.IsInArray()
        # Jump to c, .useItem_partyMenu
        # self.UseItem()
        # Jump to ItemMenuLoop
        # .useItem_closeMenu

        self.A = 0
        # 	ld [wPseudoItemID], a

        # self.UseItem()
        self.A = [wActionResultOrTookBattleTurn]
        self.A = self.A & self.A
        # Jump to z, ItemMenuLoop
        # Jump to CloseStartMenu
        # .useItem_partyMenu

        self.A = [wUpdateSpritesEnabled]
        # Stack operation: push af
        # self.UseItem()
        self.A = [wActionResultOrTookBattleTurn]
        # Compare A with $02
        # Jump to z, .partyMenuNotDisplayed
        # self.GBPalWhiteOutWithDelay3()
        # self.RestoreScreenTilesAndReloadTilePatterns()
        # Stack operation: pop af
        # 	ld [wUpdateSpritesEnabled], a

        # Jump to StartMenu_Item
        # .partyMenuNotDisplayed

        # Stack operation: pop af
        # 	ld [wUpdateSpritesEnabled], a

        # Jump to ItemMenuLoop
        # .tossItem

        # self.IsKeyItem()
        self.A = [wIsKeyItem]
        self.A = self.A & self.A
        # Jump to nz, .skipAskingQuantity
        self.A = [wCurItem]
        # self.IsItemHM()
        # Jump to c, .skipAskingQuantity
        # self.DisplayChooseQuantityMenu()
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .tossZeroItems
        # .skipAskingQuantity

        self.HL = wNumBagItems
        # self.TossItem()
        # .tossZeroItems

        # Jump to ItemMenuLoop
        # 

        # LABEL: CannotUseItemsHereText
        # 	text_far _CannotUseItemsHereText

        # 	text_end

        # 

        # LABEL: CannotGetOffHereText
        # 	text_far _CannotGetOffHereText

        # 	text_end

        # 

        # INCLUDE "data/items/use_party.asm"

        # 

        # INCLUDE "data/items/use_overworld.asm"

        # 

        # LABEL: StartMenu_TrainerInfo:
        # self.GBPalWhiteOut()
        # self.ClearScreen()
        # self.UpdateSprites()
        # 	ldh a, [hTileAnimations]

        # Stack operation: push af
        self.A = 0
        # 	ldh [hTileAnimations], a

        # self.DrawTrainerInfo()
        # 	predef DrawBadges

        self.B = SET_PAL_TRAINER_CARD
        # self.RunPaletteCommand()
        # self.GBPalNormal()
        # self.WaitForTextScrollButtonPress()
        # self.GBPalWhiteOut()
        # self.LoadFontTilePatterns()
        # self.LoadScreenTilesFromBuffer2()
        # self.RunDefaultPaletteCommand()
        # self.ReloadMapData()
        # self.LoadGBPal()
        # Stack operation: pop af
        # 	ldh [hTileAnimations], a

        # Jump to RedisplayStartMenu
        # 

        # ; loads tile patterns and draws everything except for gym leader faces / badges

        # LABEL: DrawTrainerInfo
        self.DE = RedPicFront
        # 	lb bc, BANK(RedPicFront), $01

        # 	predef DisplayPicCenteredOrUpperRight

        # self.DisableLCD()
        # 	hlcoord 0, 2

        self.A = " "
        # self.TrainerInfo_DrawVerticalLine()
        # 	hlcoord 1, 2

        # self.TrainerInfo_DrawVerticalLine()
        self.HL = vChars2 tile $07
        self.DE = vChars2 tile $00
        self.BC = 0x1c tiles
        # self.CopyData()
        self.HL = TrainerInfoTextBoxTileGraphics
        self.DE = vChars2 tile $77
        self.BC = 8 tiles
        # Stack operation: push bc
        # self.TrainerInfo_FarCopyData()
        self.HL = BlankLeaderNames
        self.DE = vChars2 tile $60
        self.BC = 0x17 tiles
        # self.TrainerInfo_FarCopyData()
        # Stack operation: pop bc
        self.HL = BadgeNumbersTileGraphics
        self.DE = vChars1 tile $58
        # self.TrainerInfo_FarCopyData()
        self.HL = GymLeaderFaceAndBadgeTileGraphics
        self.DE = vChars2 tile $20
        self.BC = 8 * 8 tiles
        self.A = BANK(GymLeaderFaceAndBadgeTileGraphics)
        # self.FarCopyData2()
        self.HL = TextBoxGraphics
        self.DE = 13 tiles
        self.HL = (self.HL + DE) & 0xFF  #  hl = colon tile pattern
        self.DE = vChars1 tile $56
        self.BC = 1 tiles
        self.A = BANK(TextBoxGraphics)
        # Stack operation: push bc
        # self.FarCopyData2()
        # Stack operation: pop bc
        self.HL = TrainerInfoTextBoxTileGraphics tile 8  #  background tile pattern
        self.DE = vChars1 tile $57
        # self.TrainerInfo_FarCopyData()
        # self.EnableLCD()
        self.HL = wTrainerInfoTextBoxWidthPlus1
        self.A = 18 + 1
        # 	ld [hli], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [hli], a

        # 	ld [hl], 1

        # 	hlcoord 0, 0

        # self.TrainerInfo_DrawTextBox()
        self.HL = wTrainerInfoTextBoxWidthPlus1
        self.A = 16 + 1
        # 	ld [hli], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [hli], a

        # 	ld [hl], 3

        # 	hlcoord 1, 10

        # self.TrainerInfo_DrawTextBox()
        # 	hlcoord 0, 10

        self.A = 0xd7
        # self.TrainerInfo_DrawVerticalLine()
        # 	hlcoord 19, 10

        # self.TrainerInfo_DrawVerticalLine()
        # 	hlcoord 6, 9

        self.DE = TrainerInfo_BadgesText
        # self.PlaceString()
        # 	hlcoord 2, 2

        self.DE = TrainerInfo_NameMoneyTimeText
        # self.PlaceString()
        # 	hlcoord 7, 2

        self.DE = wPlayerName
        # self.PlaceString()
        # 	hlcoord 8, 4

        self.DE = wPlayerMoney
        self.C = 3 | LEADING_ZEROES | LEFT_ALIGN | MONEY_SIGN
        # self.PrintBCDNumber()
        # 	hlcoord 9, 6

        self.DE = wPlayTimeHours
        # 	lb bc, LEFT_ALIGN | 1, 3

        # self.PrintNumber()
        # 	ld [hl], $d6 ; colon tile ID

        self.HL = (self.HL + 1) & 0xFF
        self.DE = wPlayTimeMinutes
        # 	lb bc, LEADING_ZEROES | 1, 2

        # Jump to PrintNumber
        # 

        # LABEL: TrainerInfo_FarCopyData
        self.A = BANK(TrainerInfoTextBoxTileGraphics)
        # Jump to FarCopyData2
        # 

        # LABEL: TrainerInfo_NameMoneyTimeText
        # 	db   "NAME/"

        # 	next "MONEY/"

        # 	next "TIME/@"

        # 

        # ; $76 is a circle tile

        # LABEL: TrainerInfo_BadgesText
        # 	db $76,"BADGES",$76,"@"

        # 

        # ; draws a text box on the trainer info screen

        # ; height is always 6

        # ; INPUT:

        # ; hl = destination address

        # ; [wTrainerInfoTextBoxWidthPlus1] = width

        # ; [wTrainerInfoTextBoxWidth] = width - 1

        # ; [wTrainerInfoTextBoxNextRowOffset] = distance from the end of a text box row to the start of the next

        # LABEL: TrainerInfo_DrawTextBox
        self.A = 0x79  #  upper left corner tile ID
        # 	lb de, $7a, $7b ; top edge and upper right corner tile ID's

        # self.TrainerInfo_DrawHorizontalEdge()  #  draw top edge
        # self.TrainerInfo_NextTextBoxRow()
        self.A = [wTrainerInfoTextBoxWidthPlus1]
        self.E = self.A
        self.D = 0
        self.C = 6  #  height of the text box
        # .loop

        # 	ld [hl], $7c ; left edge tile ID

        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], $78 ; right edge tile ID

        # self.TrainerInfo_NextTextBoxRow()
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        self.A = 0x7d  #  lower left corner tile ID
        # 	lb de, $77, $7e ; bottom edge and lower right corner tile ID's

        # 

        # LABEL: TrainerInfo_DrawHorizontalEdge
        # 	ld [hli], a ; place left corner tile

        self.A = [wTrainerInfoTextBoxWidth]
        self.C = self.A
        self.A = self.D
        # .loop

        # 	ld [hli], a ; place edge tile

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        self.A = self.E
        # 	ld [hl], a ; place right corner tile

        return
        # 

        # LABEL: TrainerInfo_NextTextBoxRow
        self.A = [wTrainerInfoTextBoxNextRowOffset]  #  distance to the start of the next row
        # .loop

        self.HL = (self.HL + 1) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # ; draws a vertical line

        # ; INPUT:

        # ; hl = address of top tile in the line

        # ; a = tile ID

        # LABEL: TrainerInfo_DrawVerticalLine
        self.DE = 0xSCREEN_WIDT
        self.C = 8
        # .loop

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: StartMenu_SaveReset:
        self.A = [wStatusFlags4]
        # 	bit BIT_LINK_CONNECTED, a

        # Jump to nz, Init
        # 	predef SaveMenu

        # self.LoadScreenTilesFromBuffer2()
        # Jump to HoldTextDisplayOpen
        # 

        # LABEL: StartMenu_Option:
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # self.ClearScreen()
        # self.UpdateSprites()
        # 	callfar DisplayOptionMenu

        # self.LoadScreenTilesFromBuffer2()
        # self.LoadTextBoxTilePatterns()
        # self.UpdateSprites()
        # Jump to RedisplayStartMenu
        # 

        # LABEL: SwitchPartyMon:
        # self.SwitchPartyMon_InitVarOrSwapData()  #  swap data
        self.A = [wSwappedMenuItem]
        # self.SwitchPartyMon_ClearGfx()
        self.A = [wCurrentMenuItem]
        # self.SwitchPartyMon_ClearGfx()
        # Jump to RedrawPartyMenu_
        # 

        # LABEL: SwitchPartyMon_ClearGfx
        # Stack operation: push af
        # 	hlcoord 0, 0

        self.BC = SCREEN_WIDTH * 2
        # self.AddNTimes()
        self.C = SCREEN_WIDTH * 2
        self.A = " "
        # .clearMonBGLoop ; clear the mon's row in the party menu

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .clearMonBGLoop
        # Stack operation: pop af
        self.HL = wShadowOAM
        self.BC = 0x10
        # self.AddNTimes()
        self.DE = 0x4
        self.C = self.E
        # .clearMonOAMLoop

        # 	ld [hl], $a0

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .clearMonOAMLoop
        # self.WaitForSoundToFinish()
        self.A = SFX_SWAP
        # Jump to PlaySound
        # 

        # LABEL: SwitchPartyMon_InitVarOrSwapData
        # ; This is used to initialise [wMenuItemToSwap] and to actually swap the data.

        self.A = [wMenuItemToSwap]
        self.A = self.A & self.A  #  has [wMenuItemToSwap] been initialised yet?
        # Jump to nz, .pickedMonsToSwap
        # ; If not, initialise [wMenuItemToSwap] so that it matches the current mon.

        self.A = [wWhichPokemon]
        self.A = (self.A + 1) & 0xFF  #  [wMenuItemToSwap] counts from 1
        # 	ld [wMenuItemToSwap], a

        return
        # .pickedMonsToSwap

        self.A = 0
        # 	ld [wPartyMenuTypeOrMessageID], a

        self.A = [wMenuItemToSwap]
        self.A = (self.A - 1) & 0xFF
        self.B = self.A
        self.A = [wCurrentMenuItem]
        # 	ld [wSwappedMenuItem], a

        # Compare A with b  #  swapping a mon with itself?
        # Jump to nz, .swappingDifferentMons
        # ; can't swap a mon with itself

        self.A = 0
        # 	ld [wMenuItemToSwap], a

        # 	ld [wPartyMenuTypeOrMessageID], a

        return
        # .swappingDifferentMons

        self.A = self.B
        # 	ld [wMenuItemToSwap], a

        # Stack operation: push hl
        # Stack operation: push de
        self.HL = wPartySpecies
        self.D = self.H
        self.E = self.L
        self.A = [wCurrentMenuItem]
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.A = [wMenuItemToSwap]
        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry2
        self.D = (self.D + 1) & 0xFF
        # .noCarry2

        self.A = [hl]
        # 	ldh [hSwapTemp], a

        self.A = [de]
        # 	ld [hl], a

        # 	ldh a, [hSwapTemp]

        # 	ld [de], a

        self.HL = wPartyMons
        self.BC = wPartyMon2 - wPartyMon1
        self.A = [wCurrentMenuItem]
        # self.AddNTimes()
        # Stack operation: push hl
        self.DE = wSwitchPartyMonTempBuffer
        self.BC = wPartyMon2 - wPartyMon1
        # self.CopyData()
        self.HL = wPartyMons
        self.BC = wPartyMon2 - wPartyMon1
        self.A = [wMenuItemToSwap]
        # self.AddNTimes()
        # Stack operation: pop de
        # Stack operation: push hl
        self.BC = wPartyMon2 - wPartyMon1
        # self.CopyData()
        # Stack operation: pop de
        self.HL = wSwitchPartyMonTempBuffer
        self.BC = wPartyMon2 - wPartyMon1
        # self.CopyData()
        self.HL = wPartyMonOT
        self.A = [wCurrentMenuItem]
        # self.SkipFixedLengthTextEntries()
        # Stack operation: push hl
        self.DE = wSwitchPartyMonTempBuffer
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wPartyMonOT
        self.A = [wMenuItemToSwap]
        # self.SkipFixedLengthTextEntries()
        # Stack operation: pop de
        # Stack operation: push hl
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # Stack operation: pop de
        self.HL = wSwitchPartyMonTempBuffer
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wPartyMonNicks
        self.A = [wCurrentMenuItem]
        # self.SkipFixedLengthTextEntries()
        # Stack operation: push hl
        self.DE = wSwitchPartyMonTempBuffer
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wPartyMonNicks
        self.A = [wMenuItemToSwap]
        # self.SkipFixedLengthTextEntries()
        # Stack operation: pop de
        # Stack operation: push hl
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # Stack operation: pop de
        self.HL = wSwitchPartyMonTempBuffer
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.A = [wMenuItemToSwap]
        # 	ld [wSwappedMenuItem], a

        self.A = 0
        # 	ld [wMenuItemToSwap], a

        # 	ld [wPartyMenuTypeOrMessageID], a

        # Stack operation: pop de
        # Stack operation: pop hl
        return

