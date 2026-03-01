class Z80_scripts_CeladonMartRoof:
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
        # LABEL: CeladonMartRoof_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonMartRoofScript_GetDrinksInBag
        # ; construct a list of all drinks in the player's bag

        self.A = 0
        # 	ld [wFilteredBagItemsCount], a

        self.DE = wFilteredBagItems
        self.HL = CeladonMartRoofDrinkList
        # .loop

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .done
        # Stack operation: push hl
        # Stack operation: push de
        # 	ld [wTempByteValue], a

        self.B = self.A
        # 	predef GetQuantityOfItemInBag

        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, .loop
        # 	; A drink is in the bag

        self.A = [wTempByteValue]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: push hl
        self.HL = wFilteredBagItemsCount
        # 	inc [hl]

        # Stack operation: pop hl
        # Jump to .loop
        # .done

        self.A = 0xff
        # 	ld [de], a

        return
        # 

        # LABEL: CeladonMartRoofDrinkList
        # 	db FRESH_WATER

        # 	db SODA_POP

        # 	db LEMONADE

        # 	db 0 ; end

        # 

        # LABEL: CeladonMartRoofScript_GiveDrinkToGirl
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.HL = CeladonMartRoofLittleGirlGiveHerWhichDrinkText
        # self.PrintText()
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = [wFilteredBagItemsCount]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wMaxMenuItem], a

        self.A = 2
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        self.A = [wFilteredBagItemsCount]
        self.A = (self.A - 1) & 0xFF
        self.BC = 2
        self.HL = 3
        # self.AddNTimes()
        self.L = (self.L - 1) & 0xFF
        self.B = self.L
        self.C = 12
        # 	hlcoord 0, 0

        # self.TextBoxBorder()
        # self.UpdateSprites()
        # self.CeladonMartRoofScript_PrintDrinksInBag()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # 	ret nz

        self.HL = wFilteredBagItems
        self.A = [wCurrentMenuItem]
        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        # 	ldh [hItemToRemoveID], a

        # Compare A with FRESH_WATER
        # Jump to z, .gaveFreshWater
        # Compare A with SODA_POP
        # Jump to z, .gaveSodaPop
        # ; gave Lemonade

        # 	CheckEvent EVENT_GOT_TM49

        # Jump to nz, .alreadyGaveDrink
        self.HL = CeladonMartRoofLittleGirlYayLemonadeText
        # self.PrintText()
        # self.RemoveItemByIDBank12()
        # 	lb bc, TM_TRI_ATTACK, 1

        # self.GiveItem()
        # Jump to nc, .bagFull
        self.HL = CeladonMartRoofLittleGirlReceivedTM49Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_TM49

        return
        # .gaveSodaPop

        # 	CheckEvent EVENT_GOT_TM48

        # Jump to nz, .alreadyGaveDrink
        self.HL = CeladonMartRoofLittleGirlYaySodaPopText
        # self.PrintText()
        # self.RemoveItemByIDBank12()
        # 	lb bc, TM_ROCK_SLIDE, 1

        # self.GiveItem()
        # Jump to nc, .bagFull
        self.HL = CeladonMartRoofLittleGirlReceivedTM48Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_TM48

        return
        # .gaveFreshWater

        # 	CheckEvent EVENT_GOT_TM13

        # Jump to nz, .alreadyGaveDrink
        self.HL = CeladonMartRoofLittleGirlYayFreshWaterText
        # self.PrintText()
        # self.RemoveItemByIDBank12()
        # 	lb bc, TM_ICE_BEAM, 1

        # self.GiveItem()
        # Jump to nc, .bagFull
        self.HL = CeladonMartRoofLittleGirlReceivedTM13Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_TM13

        return
        # .bagFull

        self.HL = CeladonMartRoofLittleGirlNoRoomText
        # Jump to PrintText
        # .alreadyGaveDrink

        self.HL = CeladonMartRoofLittleGirlImNotThirstyText
        # Jump to PrintText
        # 

        # LABEL: RemoveItemByIDBank12
        # 	farjp RemoveItemByID

        # 

        # LABEL: CeladonMartRoofLittleGirlGiveHerWhichDrinkText
        # 	text_far _CeladonMartRoofLittleGirlGiveHerWhichDrinkText

        # 	text_end

        # 

        # LABEL: CeladonMartRoofLittleGirlYayFreshWaterText
        # 	text_far _CeladonMartRoofLittleGirlYayFreshWaterText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: CeladonMartRoofLittleGirlReceivedTM13Text
        # 	text_far _CeladonMartRoofLittleGirlReceivedTM13Text

        # 	sound_get_item_1

        # 	text_far _CeladonMartRoofLittleGirlTM13ExplanationText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: CeladonMartRoofLittleGirlYaySodaPopText
        # 	text_far _CeladonMartRoofLittleGirlYaySodaPopText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: CeladonMartRoofLittleGirlReceivedTM48Text
        # 	text_far _CeladonMartRoofLittleGirlReceivedTM48Text

        # 	sound_get_item_1

        # 	text_far _CeladonMartRoofLittleGirlTM48ExplanationText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: CeladonMartRoofLittleGirlYayLemonadeText
        # 	text_far _CeladonMartRoofLittleGirlYayLemonadeText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: CeladonMartRoofLittleGirlReceivedTM49Text
        # 	text_far _CeladonMartRoofLittleGirlReceivedTM49Text

        # 	sound_get_item_1

        # 	text_far _CeladonMartRoofLittleGirlTM49ExplanationText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: CeladonMartRoofLittleGirlNoRoomText
        # 	text_far _CeladonMartRoofLittleGirlNoRoomText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: CeladonMartRoofLittleGirlImNotThirstyText
        # 	text_far _CeladonMartRoofLittleGirlImNotThirstyText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: CeladonMartRoofScript_PrintDrinksInBag
        self.HL = wFilteredBagItems
        self.A = 0
        # 	ldh [hItemCounter], a

        # .loop

        self.A = [hli]
        # Compare A with $ff
        # 	ret z

        # Stack operation: push hl
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # 	hlcoord 2, 2

        # 	ldh a, [hItemCounter]

        self.BC = SCREEN_WIDTH * 2
        # self.AddNTimes()
        self.DE = wNameBuffer
        # self.PlaceString()
        self.HL = hItemCounter
        # 	inc [hl]

        # Stack operation: pop hl
        # Jump to .loop
        # 

        # LABEL: CeladonMartRoof_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonMartRoofSuperNerdText,        TEXT_CELADONMARTROOF_SUPER_NERD

        # 	dw_const CeladonMartRoofLittleGirlText,       TEXT_CELADONMARTROOF_LITTLE_GIRL

        # 	dw_const CeladonMartRoofVendingMachineText,   TEXT_CELADONMARTROOF_VENDING_MACHINE1

        # 	dw_const CeladonMartRoofVendingMachineText,   TEXT_CELADONMARTROOF_VENDING_MACHINE2

        # 	dw_const CeladonMartRoofVendingMachineText,   TEXT_CELADONMARTROOF_VENDING_MACHINE3

        # 	dw_const CeladonMartRoofCurrentFloorSignText, TEXT_CELADONMARTROOF_CURRENT_FLOOR_SIGN

        # 

        # LABEL: CeladonMartRoofSuperNerdText
        # 	text_far _CeladonMartRoofSuperNerdText

        # 	text_end

        # 

        # LABEL: CeladonMartRoofLittleGirlText
        # 	text_asm

        # self.CeladonMartRoofScript_GetDrinksInBag()
        self.A = [wFilteredBagItemsCount]
        self.A = self.A & self.A
        # Jump to z, .noDrinksInBag
        self.A = 1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = .GiveHerADrinkText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .done
        # self.CeladonMartRoofScript_GiveDrinkToGirl()
        # Jump to .done
        # .noDrinksInBag

        self.HL = .ImThirstyText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .ImThirstyText
        # 	text_far _CeladonMartRoofLittleGirlImThirstyText

        # 	text_end

        # 

        # LABEL: .GiveHerADrinkText
        # 	text_far _CeladonMartRoofLittleGirlGiveHerADrinkText

        # 	text_end

        # 

        # LABEL: CeladonMartRoofVendingMachineText
        # 	script_vending_machine

        # 

        # LABEL: CeladonMartRoofCurrentFloorSignText
        # 	text_far _CeladonMartRoofCurrentFloorSignText

        # 	text_end


