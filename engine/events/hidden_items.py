class Z80_engine_events_hidden_items:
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
        # LABEL: HiddenItems
        self.HL = HiddenItemCoords
        # self.FindHiddenItemOrCoinsIndex()
        # 	ld [wHiddenItemOrCoinsIndex], a

        self.HL = wObtainedHiddenItemsFlags
        self.A = [wHiddenItemOrCoinsIndex]
        self.C = self.A
        self.B = FLAG_TEST
        # 	predef FlagActionPredef

        self.A = self.C
        self.A = self.A & self.A
        # 	ret nz

        # self.EnableAutoTextBoxDrawing()
        self.A = 1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.A = [wHiddenObjectFunctionArgument]  #  item ID
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # 	tx_pre_jump FoundHiddenItemText

        # 

        # INCLUDE "data/events/hidden_item_coords.asm"

        # 

        # LABEL: FoundHiddenItemText:
        # 	text_far _FoundHiddenItemText

        # 	text_asm

        self.A = [wHiddenObjectFunctionArgument]  #  item ID
        self.B = self.A
        self.C = 1
        # self.GiveItem()
        # Jump to nc, .bagFull
        self.HL = wObtainedHiddenItemsFlags
        self.A = [wHiddenItemOrCoinsIndex]
        self.C = self.A
        self.B = FLAG_SET
        # 	predef FlagActionPredef

        self.A = SFX_GET_ITEM_2
        # self.PlaySoundWaitForCurrent()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # .bagFull

        # self.WaitForTextScrollButtonPress()  #  wait for button press
        self.A = 0
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = HiddenItemBagFullText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: HiddenItemBagFullText:
        # 	text_far _HiddenItemBagFullText

        # 	text_end

        # 

        # LABEL: HiddenCoins
        self.B = COIN_CASE
        # 	predef GetQuantityOfItemInBag

        self.A = self.B
        self.A = self.A & self.A
        # 	ret z

        self.HL = HiddenCoinCoords
        # self.FindHiddenItemOrCoinsIndex()
        # 	ld [wHiddenItemOrCoinsIndex], a

        self.HL = wObtainedHiddenCoinsFlags
        self.A = [wHiddenItemOrCoinsIndex]
        self.C = self.A
        self.B = FLAG_TEST
        # 	predef FlagActionPredef

        self.A = self.C
        self.A = self.A & self.A
        # 	ret nz

        self.A = 0
        # 	ldh [hUnusedCoinsByte], a

        # 	ldh [hCoins], a

        # 	ldh [hCoins + 1], a

        self.A = [wHiddenObjectFunctionArgument]
        self.A = (self.A - COIN) & 0xFF
        # Compare A with 10
        # Jump to z, .bcd10
        # Compare A with 20
        # Jump to z, .bcd20
        # Compare A with 40
        # Jump to z, .bcd20  #  should be bcd40
        # Jump to .bcd100
        # .bcd10

        self.A = 0x10
        # 	ldh [hCoins + 1], a

        # Jump to .bcdDone
        # .bcd20

        self.A = 0x20
        # 	ldh [hCoins + 1], a

        # Jump to .bcdDone
        # .bcd40 ; due to a typo, this is never used

        self.A = 0x40
        # 	ldh [hCoins + 1], a

        # Jump to .bcdDone
        # .bcd100

        self.A = 0x1
        # 	ldh [hCoins], a

        # .bcdDone

        self.DE = wPlayerCoins + 1
        self.HL = hCoins + 1
        self.C = 0x2
        # 	predef AddBCDPredef

        self.HL = wObtainedHiddenCoinsFlags
        self.A = [wHiddenItemOrCoinsIndex]
        self.C = self.A
        self.B = FLAG_SET
        # 	predef FlagActionPredef

        # self.EnableAutoTextBoxDrawing()
        self.A = [wPlayerCoins]
        # Compare A with $99
        # Jump to nz, .roomInCoinCase
        self.A = [wPlayerCoins + 1]
        # Compare A with $99
        # Jump to nz, .roomInCoinCase
        # 	tx_pre_id DroppedHiddenCoinsText

        # Jump to .done
        # .roomInCoinCase

        # 	tx_pre_id FoundHiddenCoinsText

        # .done

        # Jump to PrintPredefTextID
        # 

        # INCLUDE "data/events/hidden_coins.asm"

        # 

        # LABEL: FoundHiddenCoinsText:
        # 	text_far _FoundHiddenCoinsText

        # 	sound_get_item_2

        # 	text_end

        # 

        # LABEL: DroppedHiddenCoinsText:
        # 	text_far _FoundHiddenCoins2Text

        # 	sound_get_item_2

        # 	text_far _DroppedHiddenCoinsText

        # 	text_end

        # 

        # LABEL: FindHiddenItemOrCoinsIndex
        self.A = [wHiddenObjectY]
        self.D = self.A
        self.A = [wHiddenObjectX]
        self.E = self.A
        self.A = [wCurMap]
        self.B = self.A
        self.C = -1
        # .loop

        self.C = (self.C + 1) & 0xFF
        self.A = [hli]
        # Compare A with -1  #  end of the list?
        # 	ret z  ; if so, we're done here

        # Compare A with b
        # Jump to nz, .next1
        self.A = [hli]
        # Compare A with d
        # Jump to nz, .next2
        self.A = [hli]
        # Compare A with e
        # Jump to nz, .loop
        self.A = self.C
        return
        # .next1

        self.HL = (self.HL + 1) & 0xFF
        # .next2

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop

