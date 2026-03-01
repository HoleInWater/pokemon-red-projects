class Z80_engine_menus_players_pc:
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
        # LABEL: PlayerPC:
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.A = ITEM_NAME
        # 	ld [wNameListType], a

        # self.SaveScreenTilesToBuffer1()
        self.A = 0
        # 	ld [wBagSavedMenuItem], a

        # 	ld [wParentMenuItem], a

        self.A = [wMiscFlags]
        # 	bit BIT_USING_GENERIC_PC, a

        # Jump to nz, PlayerPCMenu
        # ; accessing it directly

        self.A = SFX_TURN_ON_PC
        # self.PlaySound()
        self.HL = TurnedOnPC2Text
        # self.PrintText()
        # 

        # LABEL: PlayerPCMenu
        self.A = [wParentMenuItem]
        # 	ld [wCurrentMenuItem], a

        self.HL = wMiscFlags
        # 	set BIT_NO_MENU_BUTTON_SOUND, [hl]

        # self.LoadScreenTilesFromBuffer2()
        # 	hlcoord 0, 0

        self.B = 0x8
        self.C = 0xe
        # self.TextBoxBorder()
        # self.UpdateSprites()
        # 	hlcoord 2, 2

        self.DE = PlayersPCMenuEntries
        # self.PlaceString()
        self.HL = wTopMenuItemY
        self.A = 2
        # 	ld [hli], a ; wTopMenuItemY

        self.A = (self.A - 1) & 0xFF
        # 	ld [hli], a ; wTopMenuItemX

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = 3
        # 	ld [hli], a ; wMaxMenuItem

        self.A = PAD_A | PAD_B
        # 	ld [hli], a ; wMenuWatchedKeys

        self.A = 0
        # 	ld [hl], a

        self.HL = wListScrollOffset
        # 	ld [hli], a ; wListScrollOffset

        # 	ld [hl], a ; wMenuWatchMovingOutOfBounds

        # 	ld [wPlayerMonNumber], a

        self.HL = WhatDoYouWantText
        # self.PrintText()
        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, ExitPlayerPC
        # self.PlaceUnfilledArrowMenuCursor()
        self.A = [wCurrentMenuItem]
        # 	ld [wParentMenuItem], a

        self.A = self.A & self.A
        # Jump to z, PlayerPCWithdraw
        self.A = (self.A - 1) & 0xFF
        # Jump to z, PlayerPCDeposit
        self.A = (self.A - 1) & 0xFF
        # Jump to z, PlayerPCToss
        # 

        # LABEL: ExitPlayerPC
        self.A = [wMiscFlags]
        # 	bit BIT_USING_GENERIC_PC, a

        # Jump to nz, .next
        # ; accessing it directly

        self.A = SFX_TURN_OFF_PC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # .next

        self.HL = wMiscFlags
        # 	res BIT_NO_MENU_BUTTON_SOUND, [hl]

        # self.LoadScreenTilesFromBuffer2()
        self.A = 0
        # 	ld [wListScrollOffset], a

        # 	ld [wBagSavedMenuItem], a

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.A = 0
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        return
        # 

        # LABEL: PlayerPCDeposit
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wListScrollOffset], a

        self.A = [wNumBagItems]
        self.A = self.A & self.A
        # Jump to nz, .loop
        self.HL = NothingToDepositText
        # self.PrintText()
        # Jump to PlayerPCMenu
        # .loop

        self.HL = WhatToDepositText
        # self.PrintText()
        self.HL = wNumBagItems
        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        self.A = 0
        # 	ld [wPrintItemPrices], a

        self.A = ITEMLISTMENU
        # 	ld [wListMenuID], a

        # self.DisplayListMenuID()
        # Jump to c, PlayerPCMenu
        # self.IsKeyItem()
        self.A = 1
        # 	ld [wItemQuantity], a

        self.A = [wIsKeyItem]
        self.A = self.A & self.A
        # Jump to nz, .next
        # ; if it's not a key item, there can be more than one of the item

        self.HL = DepositHowManyText
        # self.PrintText()
        # self.DisplayChooseQuantityMenu()
        # Compare A with $ff
        # Jump to z, .loop
        # .next

        self.HL = wNumBoxItems
        # self.AddItemToInventory()
        # Jump to c, .roomAvailable
        self.HL = NoRoomToStoreText
        # self.PrintText()
        # Jump to .loop
        # .roomAvailable

        self.HL = wNumBagItems
        # self.RemoveItemFromInventory()
        # self.WaitForSoundToFinish()
        self.A = SFX_WITHDRAW_DEPOSIT
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        self.HL = ItemWasStoredText
        # self.PrintText()
        # Jump to .loop
        # 

        # LABEL: PlayerPCWithdraw
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wListScrollOffset], a

        self.A = [wNumBoxItems]
        self.A = self.A & self.A
        # Jump to nz, .loop
        self.HL = NothingStoredText
        # self.PrintText()
        # Jump to PlayerPCMenu
        # .loop

        self.HL = WhatToWithdrawText
        # self.PrintText()
        self.HL = wNumBoxItems
        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        self.A = 0
        # 	ld [wPrintItemPrices], a

        self.A = ITEMLISTMENU
        # 	ld [wListMenuID], a

        # self.DisplayListMenuID()
        # Jump to c, PlayerPCMenu
        # self.IsKeyItem()
        self.A = 1
        # 	ld [wItemQuantity], a

        self.A = [wIsKeyItem]
        self.A = self.A & self.A
        # Jump to nz, .next
        # ; if it's not a key item, there can be more than one of the item

        self.HL = WithdrawHowManyText
        # self.PrintText()
        # self.DisplayChooseQuantityMenu()
        # Compare A with $ff
        # Jump to z, .loop
        # .next

        self.HL = wNumBagItems
        # self.AddItemToInventory()
        # Jump to c, .roomAvailable
        self.HL = CantCarryMoreText
        # self.PrintText()
        # Jump to .loop
        # .roomAvailable

        self.HL = wNumBoxItems
        # self.RemoveItemFromInventory()
        # self.WaitForSoundToFinish()
        self.A = SFX_WITHDRAW_DEPOSIT
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        self.HL = WithdrewItemText
        # self.PrintText()
        # Jump to .loop
        # 

        # LABEL: PlayerPCToss
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wListScrollOffset], a

        self.A = [wNumBoxItems]
        self.A = self.A & self.A
        # Jump to nz, .loop
        self.HL = NothingStoredText
        # self.PrintText()
        # Jump to PlayerPCMenu
        # .loop

        self.HL = WhatToTossText
        # self.PrintText()
        self.HL = wNumBoxItems
        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        self.A = 0
        # 	ld [wPrintItemPrices], a

        self.A = ITEMLISTMENU
        # 	ld [wListMenuID], a

        # Stack operation: push hl
        # self.DisplayListMenuID()
        # Stack operation: pop hl
        # Jump to c, PlayerPCMenu
        # Stack operation: push hl
        # self.IsKeyItem()
        # Stack operation: pop hl
        self.A = 1
        # 	ld [wItemQuantity], a

        self.A = [wIsKeyItem]
        self.A = self.A & self.A
        # Jump to nz, .next
        self.A = [wCurItem]
        # self.IsItemHM()
        # Jump to c, .next
        # ; if it's not a key item, there can be more than one of the item

        # Stack operation: push hl
        self.HL = TossHowManyText
        # self.PrintText()
        # self.DisplayChooseQuantityMenu()
        # Stack operation: pop hl
        # Compare A with $ff
        # Jump to z, .loop
        # .next

        # self.TossItem()  #  disallows tossing key items
        # Jump to .loop
        # 

        # LABEL: PlayersPCMenuEntries
        # 	db   "WITHDRAW ITEM"

        # 	next "DEPOSIT ITEM"

        # 	next "TOSS ITEM"

        # 	next "LOG OFF@"

        # 

        # LABEL: TurnedOnPC2Text
        # 	text_far _TurnedOnPC2Text

        # 	text_end

        # 

        # LABEL: WhatDoYouWantText
        # 	text_far _WhatDoYouWantText

        # 	text_end

        # 

        # LABEL: WhatToDepositText
        # 	text_far _WhatToDepositText

        # 	text_end

        # 

        # LABEL: DepositHowManyText
        # 	text_far _DepositHowManyText

        # 	text_end

        # 

        # LABEL: ItemWasStoredText
        # 	text_far _ItemWasStoredText

        # 	text_end

        # 

        # LABEL: NothingToDepositText
        # 	text_far _NothingToDepositText

        # 	text_end

        # 

        # LABEL: NoRoomToStoreText
        # 	text_far _NoRoomToStoreText

        # 	text_end

        # 

        # LABEL: WhatToWithdrawText
        # 	text_far _WhatToWithdrawText

        # 	text_end

        # 

        # LABEL: WithdrawHowManyText
        # 	text_far _WithdrawHowManyText

        # 	text_end

        # 

        # LABEL: WithdrewItemText
        # 	text_far _WithdrewItemText

        # 	text_end

        # 

        # LABEL: NothingStoredText
        # 	text_far _NothingStoredText

        # 	text_end

        # 

        # LABEL: CantCarryMoreText
        # 	text_far _CantCarryMoreText

        # 	text_end

        # 

        # LABEL: WhatToTossText
        # 	text_far _WhatToTossText

        # 	text_end

        # 

        # LABEL: TossHowManyText
        # 	text_far _TossHowManyText

        # 	text_end


