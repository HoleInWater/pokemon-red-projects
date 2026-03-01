class Z80_engine_events_pokemart:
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
        # LABEL: DisplayPokemartDialogue_:
        self.A = [wListScrollOffset]
        # 	ld [wSavedListScrollOffset], a

        # self.UpdateSprites()
        self.A = 0
        # 	ld [wBoughtOrSoldItemInMart], a

        # .loop

        self.A = 0
        # 	ld [wListScrollOffset], a

        # 	ld [wCurrentMenuItem], a

        # 	ld [wPlayerMonNumber], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wPrintItemPrices], a

        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.A = BUY_SELL_QUIT_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # 

        # ; This code is useless. It copies the address of the pokemart's inventory to hl,

        # ; but the address is never used.

        self.HL = wItemListPointer
        self.A = [hli]
        self.L = [hl]
        self.H = self.A
        # 

        self.A = [wMenuExitMethod]
        # Compare A with CANCELLED_MENU
        # Jump to z, .done
        self.A = [wChosenMenuItem]
        self.A = self.A & self.A  #  buying?
        # Jump to z, .buyMenu
        self.A = (self.A - 1) & 0xFF  #  selling?
        # Jump to z, .sellMenu
        self.A = (self.A - 1) & 0xFF  #  quitting?
        # Jump to z, .done
        # .sellMenu

        # 

        # ; the same variables are set again below, so this code has no effect

        self.A = 0
        # 	ld [wPrintItemPrices], a

        self.A = INIT_BAG_ITEM_LIST
        # 	ld [wInitListType], a

        # 	callfar InitList

        # 

        self.A = [wNumBagItems]
        self.A = self.A & self.A
        # Jump to z, .bagEmpty
        self.HL = PokemonSellingGreetingText
        # self.PrintText()
        # self.SaveScreenTilesToBuffer1()  #  save screen
        # .sellMenuLoop

        # self.LoadScreenTilesFromBuffer1()  #  restore saved screen
        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  draw money text box
        self.HL = wNumBagItems
        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        self.A = 0
        # 	ld [wPrintItemPrices], a

        # 	ld [wCurrentMenuItem], a

        self.A = ITEMLISTMENU
        # 	ld [wListMenuID], a

        # self.DisplayListMenuID()
        # Jump to c, .returnToMainPokemartMenu  #  if the player closed the menu
        # .confirmItemSale ; if the player is trying to sell a specific item

        # self.IsKeyItem()
        self.A = [wIsKeyItem]
        self.A = self.A & self.A
        # Jump to nz, .unsellableItem
        self.A = [wCurItem]
        # self.IsItemHM()
        # Jump to c, .unsellableItem
        self.A = PRICEDITEMLISTMENU
        # 	ld [wListMenuID], a

        # 	ldh [hHalveItemPrices], a ; halve prices when selling

        # self.DisplayChooseQuantityMenu()
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .sellMenuLoop  #  if the player closed the choose quantity menu with the B button
        self.HL = PokemartTellSellPriceText
        # 	lb bc, 14, 1 ; location that PrintText always prints to, this is useless

        # self.PrintText()
        # 	hlcoord 14, 7

        # 	lb bc, 8, 15

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  yes/no menu
        self.A = [wMenuExitMethod]
        # Compare A with CHOSE_SECOND_ITEM
        # Jump to z, .sellMenuLoop  #  if the player chose No or pressed the B button
        # 

        # ; The following code is supposed to check if the player chose No, but the above

        # ; check already catches it.

        self.A = [wChosenMenuItem]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .sellMenuLoop
        # 

        # .sellItem

        self.A = [wBoughtOrSoldItemInMart]
        self.A = self.A & self.A
        # Jump to nz, .skipSettingFlag1
        self.A = (self.A + 1) & 0xFF
        # 	ld [wBoughtOrSoldItemInMart], a

        # .skipSettingFlag1

        # self.AddAmountSoldToMoney()
        self.HL = wNumBagItems
        # self.RemoveItemFromInventory()
        # Jump to .sellMenuLoop
        # .unsellableItem

        self.HL = PokemartUnsellableItemText
        # self.PrintText()
        # Jump to .returnToMainPokemartMenu
        # .bagEmpty

        self.HL = PokemartItemBagEmptyText
        # self.PrintText()
        # self.SaveScreenTilesToBuffer1()
        # Jump to .returnToMainPokemartMenu
        # .buyMenu

        # 

        # ; the same variables are set again below, so this code has no effect

        self.A = 1
        # 	ld [wPrintItemPrices], a

        self.A = INIT_OTHER_ITEM_LIST
        # 	ld [wInitListType], a

        # 	callfar InitList

        # 

        self.HL = PokemartBuyingGreetingText
        # self.PrintText()
        # self.SaveScreenTilesToBuffer1()
        # .buyMenuLoop

        # self.LoadScreenTilesFromBuffer1()
        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.HL = wItemList
        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        self.A = 0
        # 	ld [wCurrentMenuItem], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wPrintItemPrices], a

        self.A = (self.A + 1) & 0xFF  #  a = 2 (PRICEDITEMLISTMENU)
        # 	ld [wListMenuID], a

        # self.DisplayListMenuID()
        # Jump to c, .returnToMainPokemartMenu  #  if the player closed the menu
        self.A = 99
        # 	ld [wMaxItemQuantity], a

        self.A = 0
        # 	ldh [hHalveItemPrices], a ; don't halve item prices when buying

        # self.DisplayChooseQuantityMenu()
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .buyMenuLoop  #  if the player closed the choose quantity menu with the B button
        self.A = [wCurItem]
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # self.CopyToStringBuffer()
        self.HL = PokemartTellBuyPriceText
        # self.PrintText()
        # 	hlcoord 14, 7

        # 	lb bc, 8, 15

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  yes/no menu
        self.A = [wMenuExitMethod]
        # Compare A with CHOSE_SECOND_ITEM
        # Jump to z, .buyMenuLoop  #  if the player chose No or pressed the B button
        # 

        # ; The following code is supposed to check if the player chose No, but the above

        # ; check already catches it.

        self.A = [wChosenMenuItem]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .buyMenuLoop
        # 

        # .buyItem

        # self..isThereEnoughMoney()
        # Jump to c, .notEnoughMoney
        self.HL = wNumBagItems
        # self.AddItemToInventory()
        # Jump to nc, .bagFull
        # self.SubtractAmountPaidFromMoney()
        self.A = [wBoughtOrSoldItemInMart]
        self.A = self.A & self.A
        # Jump to nz, .skipSettingFlag2
        self.A = 1
        # 	ld [wBoughtOrSoldItemInMart], a

        # .skipSettingFlag2

        self.A = SFX_PURCHASE
        # self.PlaySoundWaitForCurrent()
        # self.WaitForSoundToFinish()
        self.HL = PokemartBoughtItemText
        # self.PrintText()
        # Jump to .buyMenuLoop
        # .returnToMainPokemartMenu

        # self.LoadScreenTilesFromBuffer1()
        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.HL = PokemartAnythingElseText
        # self.PrintText()
        # Jump to .loop
        # .isThereEnoughMoney

        self.DE = wPlayerMoney
        self.HL = hMoney
        self.C = 3  #  length of money in bytes
        # Jump to StringCmp
        # .notEnoughMoney

        self.HL = PokemartNotEnoughMoneyText
        # self.PrintText()
        # Jump to .returnToMainPokemartMenu
        # .bagFull

        self.HL = PokemartItemBagFullText
        # self.PrintText()
        # Jump to .returnToMainPokemartMenu
        # .done

        self.HL = PokemartThankYouText
        # self.PrintText()
        self.A = 1
        # 	ld [wUpdateSpritesEnabled], a

        # self.UpdateSprites()
        self.A = [wSavedListScrollOffset]
        # 	ld [wListScrollOffset], a

        return
        # 

        # LABEL: PokemartBuyingGreetingText
        # 	text_far _PokemartBuyingGreetingText

        # 	text_end

        # 

        # LABEL: PokemartTellBuyPriceText
        # 	text_far _PokemartTellBuyPriceText

        # 	text_end

        # 

        # LABEL: PokemartBoughtItemText
        # 	text_far _PokemartBoughtItemText

        # 	text_end

        # 

        # LABEL: PokemartNotEnoughMoneyText
        # 	text_far _PokemartNotEnoughMoneyText

        # 	text_end

        # 

        # LABEL: PokemartItemBagFullText
        # 	text_far _PokemartItemBagFullText

        # 	text_end

        # 

        # LABEL: PokemonSellingGreetingText
        # 	text_far _PokemonSellingGreetingText

        # 	text_end

        # 

        # LABEL: PokemartTellSellPriceText
        # 	text_far _PokemartTellSellPriceText

        # 	text_end

        # 

        # LABEL: PokemartItemBagEmptyText
        # 	text_far _PokemartItemBagEmptyText

        # 	text_end

        # 

        # LABEL: PokemartUnsellableItemText
        # 	text_far _PokemartUnsellableItemText

        # 	text_end

        # 

        # LABEL: PokemartThankYouText
        # 	text_far _PokemartThankYouText

        # 	text_end

        # 

        # LABEL: PokemartAnythingElseText
        # 	text_far _PokemartAnythingElseText

        # 	text_end


