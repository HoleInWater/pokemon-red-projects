class Z80_home_list_menu:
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
        # ; INPUT:

        # ; [wListMenuID] = list menu ID

        # ; [wListPointer] = address of the list (2 bytes)

        # LABEL: DisplayListMenuID:
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a ; disable auto-transfer

        self.A = 1
        # 	ldh [hJoy7], a ; joypad state update flag

        self.A = [wBattleType]
        self.A = self.A & self.A  #  is it the Old Man battle?
        # Jump to nz, .specialBattleType
        self.A = 0x01  #  hardcoded bank
        # Jump to .bankswitch
        # .specialBattleType ; Old Man battle

        self.A = BANK(DisplayBattleMenu)
        # .bankswitch

        # self.BankswitchHome()
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.A = 0
        # 	ld [wMenuItemToSwap], a ; 0 means no item is currently being swapped

        # 	ld [wListCount], a

        self.A = [wListPointer]
        self.L = self.A
        self.A = [wListPointer + 1]
        self.H = self.A  #  hl = address of the list
        self.A = [hl]  #  the first byte is the number of entries in the list
        # 	ld [wListCount], a

        self.A = LIST_MENU_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  draw the menu text box
        # self.UpdateSprites()  #  disable sprites behind the text box
        # ; the code up to .skipMovingSprites appears to be useless

        # 	hlcoord 4, 2 ; coordinates of upper left corner of menu text box

        # 	lb de, 9, 14 ; height and width of menu text box

        self.A = [wListMenuID]
        self.A = self.A & self.A  #  PCPOKEMONLISTMENU?
        # Jump to nz, .skipMovingSprites
        # self.UpdateSprites()
        # .skipMovingSprites

        self.A = 1  #  max menu item ID is 1 if the list has less than 2 entries
        # 	ld [wMenuWatchMovingOutOfBounds], a

        self.A = [wListCount]
        # Compare A with 2  #  does the list have less than 2 entries?
        # Jump to c, .setMenuVariables
        self.A = 2  #  max menu item ID is 2 if the list has at least 2 entries
        # .setMenuVariables

        # 	ld [wMaxMenuItem], a

        self.A = 4
        # 	ld [wTopMenuItemY], a

        self.A = 5
        # 	ld [wTopMenuItemX], a

        self.A = PAD_A | PAD_B | PAD_SELECT
        # 	ld [wMenuWatchedKeys], a

        self.C = 10
        # self.DelayFrames()
        # 

        # LABEL: DisplayListMenuIDLoop:
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a ; disable transfer

        # self.PrintListMenuEntries()
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a ; enable transfer

        # self.Delay3()
        self.A = [wBattleType]
        self.A = self.A & self.A  #  is it the Old Man battle?
        # Jump to z, .notOldManBattle
        # .oldManBattle

        self.A = "▶"
        # 	ldcoord_a 5, 4 ; place menu cursor in front of first menu entry

        self.C = 80
        # self.DelayFrames()
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	hlcoord 5, 4

        self.A = self.L
        # 	ld [wMenuCursorLocation], a

        self.A = self.H
        # 	ld [wMenuCursorLocation + 1], a

        # Jump to .buttonAPressed
        # .notOldManBattle

        # self.LoadGBPal()
        # self.HandleMenuInput()
        # Stack operation: push af
        # self.PlaceMenuCursor()
        # Stack operation: pop af
        # 	bit B_PAD_A, a

        # Jump to z, .checkOtherKeys
        # .buttonAPressed

        self.A = [wCurrentMenuItem]
        # self.PlaceUnfilledArrowMenuCursor()
        # 

        # ; pointless because both values are overwritten before they are read

        self.A = 0x01
        # 	ld [wMenuExitMethod], a

        # 	ld [wChosenMenuItem], a

        # 

        self.A = 0
        # 	ld [wMenuWatchMovingOutOfBounds], a

        self.A = [wCurrentMenuItem]
        self.C = self.A
        self.A = [wListScrollOffset]
        # 	add c

        self.C = self.A
        self.A = [wListCount]
        self.A = self.A & self.A  #  is the list empty?
        # Jump to z, ExitListMenu  #  if so, exit the menu
        self.A = (self.A - 1) & 0xFF
        # Compare A with c  #  did the player select Cancel?
        # Jump to c, ExitListMenu  #  if so, exit the menu
        self.A = self.C
        # 	ld [wWhichPokemon], a

        self.A = [wListMenuID]
        # Compare A with ITEMLISTMENU
        # Jump to nz, .skipMultiplying
        # ; if it's an item menu

        # 	sla c ; item entries are 2 bytes long, so multiply by 2

        # .skipMultiplying

        self.A = [wListPointer]
        self.L = self.A
        self.A = [wListPointer + 1]
        self.H = self.A
        self.HL = (self.HL + 1) & 0xFF  #  hl = beginning of list entries
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wCurListMenuItem], a

        self.A = [wListMenuID]
        self.A = self.A & self.A  #  PCPOKEMONLISTMENU?
        # Jump to z, .pokemonList
        # ; if it's an item menu

        # 	ASSERT wCurListMenuItem == wCurItem

        # Stack operation: push hl
        # self.GetItemPrice()
        # Stack operation: pop hl
        self.A = [wListMenuID]
        # Compare A with ITEMLISTMENU
        # Jump to nz, .skipGettingQuantity
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]  #  a = item quantity
        # 	ld [wMaxItemQuantity], a

        # .skipGettingQuantity

        self.A = [wCurItem]
        # 	ld [wNameListIndex], a

        self.A = BANK(ItemNames)
        # 	ld [wPredefBank], a

        # self.GetName()
        # Jump to .storeChosenEntry
        # .pokemonList

        # 	ASSERT wCurListMenuItem == wCurPartySpecies

        self.HL = wPartyCount
        self.A = [wListPointer]
        # Compare A with l  #  is it a list of party pokemon or box pokemon?
        self.HL = wPartyMonNicks
        # Jump to z, .getPokemonName
        self.HL = wBoxMonNicks  #  box pokemon names
        # .getPokemonName

        self.A = [wWhichPokemon]
        # self.GetPartyMonName()
        # .storeChosenEntry ; store the menu entry that the player chose and return

        self.DE = wNameBuffer
        # self.CopyToStringBuffer()
        self.A = CHOSE_MENU_ITEM
        # 	ld [wMenuExitMethod], a

        self.A = [wCurrentMenuItem]
        # 	ld [wChosenMenuItem], a

        self.A = 0
        # 	ldh [hJoy7], a ; joypad state update flag

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # Jump to BankswitchBack
        # .checkOtherKeys ; check B, SELECT, Up, and Down keys

        # 	bit B_PAD_B, a

        # Jump to nz, ExitListMenu  #  if so, exit the menu
        # 	bit B_PAD_SELECT, a

        # Jump to nz, HandleItemListSwapping  #  if so, allow the player to swap menu entries
        self.B = self.A
        # 	bit B_PAD_DOWN, b

        self.HL = wListScrollOffset
        # Jump to z, .upPressed
        # .downPressed

        self.A = [hl]
        # 	add 3

        self.B = self.A
        self.A = [wListCount]
        # Compare A with b  #  will going down scroll past the Cancel button?
        # Jump to c, DisplayListMenuIDLoop
        # 	inc [hl] ; if not, go down

        # Jump to DisplayListMenuIDLoop
        # .upPressed

        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, DisplayListMenuIDLoop
        # 	dec [hl]

        # Jump to DisplayListMenuIDLoop
        # 

        # LABEL: DisplayChooseQuantityMenu:
        # ; text box dimensions/coordinates for just quantity

        # 	hlcoord 15, 9

        self.B = 1  #  height
        self.C = 3  #  width
        self.A = [wListMenuID]
        # Compare A with PRICEDITEMLISTMENU
        # Jump to nz, .drawTextBox
        # ; text box dimensions/coordinates for quantity and price

        # 	hlcoord 7, 9

        self.B = 1  #  height
        self.C = 11  #  width
        # .drawTextBox

        # self.TextBoxBorder()
        # 	hlcoord 16, 10

        self.A = [wListMenuID]
        # Compare A with PRICEDITEMLISTMENU
        # Jump to nz, .printInitialQuantity
        # 	hlcoord 8, 10

        # .printInitialQuantity

        self.DE = InitialQuantityText
        # self.PlaceString()
        self.A = 0
        # 	ld [wItemQuantity], a ; initialize current quantity to 0

        # Jump to .incrementQuantity
        # .waitForKeyPressLoop

        # self.JoypadLowSensitivity()
        # 	ldh a, [hJoyPressed] ; newly pressed buttons

        # 	bit B_PAD_A, a

        # Jump to nz, .buttonAPressed
        # 	bit B_PAD_B, a

        # Jump to nz, .buttonBPressed
        # 	bit B_PAD_UP, a

        # Jump to nz, .incrementQuantity
        # 	bit B_PAD_DOWN, a

        # Jump to nz, .decrementQuantity
        # Jump to .waitForKeyPressLoop
        # .incrementQuantity

        self.A = [wMaxItemQuantity]
        self.A = (self.A + 1) & 0xFF
        self.B = self.A
        self.HL = wItemQuantity  #  current quantity
        # 	inc [hl]

        self.A = [hl]
        # Compare A with b
        # Jump to nz, .handleNewQuantity
        # ; wrap to 1 if the player goes above the max quantity

        self.A = 1
        # 	ld [hl], a

        # Jump to .handleNewQuantity
        # .decrementQuantity

        self.HL = wItemQuantity  #  current quantity
        # 	dec [hl]

        # Jump to nz, .handleNewQuantity
        # ; wrap to the max quantity if the player goes below 1

        self.A = [wMaxItemQuantity]
        # 	ld [hl], a

        # .handleNewQuantity

        # 	hlcoord 17, 10

        self.A = [wListMenuID]
        # Compare A with PRICEDITEMLISTMENU
        # Jump to nz, .printQuantity
        # .printPrice

        self.C = 0x03
        self.A = [wItemQuantity]
        self.B = self.A
        self.HL = hMoney  #  total price
        # ; initialize total price to 0

        self.A = 0
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # .addLoop ; loop to multiply the individual price by the quantity to get the total price

        self.DE = hMoney + 2
        self.HL = hItemPrice + 2
        # Stack operation: push bc
        # 	predef AddBCDPredef ; add the individual price to the current sum

        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .addLoop
        # 	ldh a, [hHalveItemPrices]

        self.A = self.A & self.A  #  should the price be halved (for selling items)?
        # Jump to z, .skipHalvingPrice
        self.A = 0
        # 	ldh [hDivideBCDDivisor], a

        # 	ldh [hDivideBCDDivisor + 1], a

        self.A = 0x02
        # 	ldh [hDivideBCDDivisor + 2], a

        # 	predef DivideBCDPredef3 ; halves the price

        # ; store the halved price

        # 	ldh a, [hDivideBCDQuotient]

        # 	ldh [hMoney], a

        # 	ldh a, [hDivideBCDQuotient + 1]

        # 	ldh [hMoney + 1], a

        # 	ldh a, [hDivideBCDQuotient + 2]

        # 	ldh [hMoney + 2], a

        # .skipHalvingPrice

        # 	hlcoord 12, 10

        self.DE = SpacesBetweenQuantityAndPriceText
        # self.PlaceString()
        self.DE = hMoney  #  total price
        self.C = 3 | LEADING_ZEROES | MONEY_SIGN
        # self.PrintBCDNumber()
        # 	hlcoord 9, 10

        # .printQuantity

        self.DE = wItemQuantity  #  current quantity
        # 	lb bc, LEADING_ZEROES | 1, 2 ; 1 byte, 2 digits

        # self.PrintNumber()
        # Jump to .waitForKeyPressLoop
        # .buttonAPressed ; the player chose to make the transaction

        self.A = 0
        # 	ld [wMenuItemToSwap], a ; 0 means no item is currently being swapped

        return
        # .buttonBPressed ; the player chose to cancel the transaction

        self.A = 0
        # 	ld [wMenuItemToSwap], a ; 0 means no item is currently being swapped

        self.A = 0xff
        return
        # 

        # LABEL: InitialQuantityText:
        # 	db "×01@"

        # 

        # LABEL: SpacesBetweenQuantityAndPriceText:
        # 	db "      @"

        # 

        # LABEL: ExitListMenu:
        self.A = [wCurrentMenuItem]
        # 	ld [wChosenMenuItem], a

        self.A = CANCELLED_MENU
        # 	ld [wMenuExitMethod], a

        # 	ld [wMenuWatchMovingOutOfBounds], a

        self.A = 0
        # 	ldh [hJoy7], a

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.BankswitchBack()
        self.A = 0
        # 	ld [wMenuItemToSwap], a ; 0 means no item is currently being swapped

        # 	scf

        return
        # 

        # LABEL: PrintListMenuEntries:
        # 	hlcoord 5, 3

        self.B = 9
        self.C = 14
        # self.ClearScreenArea()
        self.A = [wListPointer]
        self.E = self.A
        self.A = [wListPointer + 1]
        self.D = self.A
        self.DE = (self.DE + 1) & 0xFF  #  de = beginning of list entries
        self.A = [wListScrollOffset]
        self.C = self.A
        self.A = [wListMenuID]
        # Compare A with ITEMLISTMENU
        self.A = self.C
        # Jump to nz, .skipMultiplying
        # ; if it's an item menu

        # ; item entries are 2 bytes long, so multiply by 2

        # 	sla a

        # 	sla c

        # .skipMultiplying

        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        # 	hlcoord 6, 4 ; coordinates of first list entry name

        self.B = 4  #  print 4 names
        # .loop

        self.A = self.B
        # 	ld [wWhichPokemon], a

        self.A = [de]
        # 	ld [wNamedObjectIndex], a

        # Compare A with $ff
        # Jump to z, .printCancelMenuItem
        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        # Stack operation: push hl
        # Stack operation: push de
        self.A = [wListMenuID]
        self.A = self.A & self.A  #  PCPOKEMONLISTMENU?
        # Jump to z, .pokemonPCMenu
        # Compare A with MOVESLISTMENU
        # Jump to z, .movesMenu
        # .itemMenu

        # self.GetItemName()
        # Jump to .placeNameString
        # .pokemonPCMenu

        # Stack operation: push hl
        self.HL = wPartyCount
        self.A = [wListPointer]
        # Compare A with l  #  is it a list of party pokemon or box pokemon?
        self.HL = wPartyMonNicks
        # Jump to z, .getPokemonName
        self.HL = wBoxMonNicks  #  box pokemon names
        # .getPokemonName

        self.A = [wWhichPokemon]
        self.B = self.A
        self.A = 4
        self.A = (self.A - self.B) & 0xFF
        self.B = self.A
        self.A = [wListScrollOffset]
        # 	add b

        # self.GetPartyMonName()
        # Stack operation: pop hl
        # Jump to .placeNameString
        # .movesMenu

        # self.GetMoveName()
        # .placeNameString

        # self.PlaceString()
        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = [wPrintItemPrices]
        self.A = self.A & self.A  #  should prices be printed?
        # Jump to z, .skipPrintingItemPrice
        # .printItemPrice

        # Stack operation: push hl
        self.A = [de]
        self.DE = ItemPrices
        # 	ld [wCurItem], a

        # self.GetItemPrice()
        # Stack operation: pop hl
        self.BC = SCREEN_WIDTH + 5  #  1 row down and 5 columns right
        self.HL = (self.HL + BC) & 0xFF
        self.C = 3 | LEADING_ZEROES | MONEY_SIGN
        # self.PrintBCDNumber()
        # .skipPrintingItemPrice

        self.A = [wListMenuID]
        self.A = self.A & self.A  #  PCPOKEMONLISTMENU?
        # Jump to nz, .skipPrintingPokemonLevel
        # .printPokemonLevel

        self.A = [wNamedObjectIndex]
        # Stack operation: push af
        # Stack operation: push hl
        self.HL = wPartyCount
        self.A = [wListPointer]
        # Compare A with l  #  is it a list of party pokemon or box pokemon?
        self.A = PLAYER_PARTY_DATA
        # Jump to z, .next
        self.A = BOX_DATA
        # .next

        # 	ld [wMonDataLocation], a

        self.HL = wWhichPokemon
        self.A = [hl]
        self.B = self.A
        self.A = 0x04
        self.A = (self.A - self.B) & 0xFF
        self.B = self.A
        self.A = [wListScrollOffset]
        # 	add b

        # 	ld [hl], a

        # self.LoadMonData()
        self.A = [wMonDataLocation]
        self.A = self.A & self.A  #  is it a list of party pokemon or box pokemon?
        # Jump to z, .skipCopyingLevel
        # .copyLevel

        self.A = [wLoadedMonBoxLevel]
        # 	ld [wLoadedMonLevel], a

        # .skipCopyingLevel

        # Stack operation: pop hl
        self.BC = 0x1c
        self.HL = (self.HL + BC) & 0xFF
        # self.PrintLevel()
        # Stack operation: pop af
        # 	ld [wNamedObjectIndex], a

        # .skipPrintingPokemonLevel

        # Stack operation: pop hl
        # Stack operation: pop de
        self.DE = (self.DE + 1) & 0xFF
        self.A = [wListMenuID]
        # Compare A with ITEMLISTMENU
        # Jump to nz, .nextListEntry
        # .printItemQuantity

        self.A = [wNamedObjectIndex]
        # 	ld [wCurItem], a

        # self.IsKeyItem()  #  check if item is unsellable
        self.A = [wIsKeyItem]
        self.A = self.A & self.A  #  is the item unsellable?
        # Jump to nz, .skipPrintingItemQuantity  #  if so, don't print the quantity
        # Stack operation: push hl
        self.BC = SCREEN_WIDTH + 8  #  1 row down and 8 columns right
        self.HL = (self.HL + BC) & 0xFF
        self.A = "×"
        # 	ld [hli], a

        self.A = [wNamedObjectIndex]
        # Stack operation: push af
        self.A = [de]
        # 	ld [wMaxItemQuantity], a

        # Stack operation: push de
        self.DE = wTempByteValue
        # 	ld [de], a

        # 	lb bc, 1, 2

        # self.PrintNumber()
        # Stack operation: pop de
        # Stack operation: pop af
        # 	ld [wNamedObjectIndex], a

        # Stack operation: pop hl
        # .skipPrintingItemQuantity

        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C + 1) & 0xFF
        # Stack operation: push bc
        self.C = (self.C + 1) & 0xFF
        self.A = [wMenuItemToSwap]  #  ID of item chosen for swapping (counts from 1)
        self.A = self.A & self.A  #  is an item being swapped?
        # Jump to z, .nextListEntry
        # 	sla a

        # Compare A with c  #  is it this item?
        # Jump to nz, .nextListEntry
        self.HL = (self.HL - 1) & 0xFF
        self.A = "▷"
        # 	ld [hli], a

        # .nextListEntry

        self.BC = 0x2 * SCREEN_WIDT  #  2 rows
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        self.BC = -8
        self.HL = (self.HL + BC) & 0xFF
        self.A = "▼"
        # 	ld [hl], a

        return
        # .printCancelMenuItem

        self.DE = ListMenuCancelText
        # Jump to PlaceString
        # 

        # LABEL: ListMenuCancelText:
        # 	db "CANCEL@"


