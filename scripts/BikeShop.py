class Z80_scripts_BikeShop:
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
        # LABEL: BikeShop_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: BikeShop_TextPointers
        # 	def_text_pointers

        # 	dw_const BikeShopClerkText,             TEXT_BIKESHOP_CLERK

        # 	dw_const BikeShopMiddleAgedWomanText,   TEXT_BIKESHOP_MIDDLE_AGED_WOMAN

        # 	dw_const BikeShopYoungsterText,         TEXT_BIKESHOP_YOUNGSTER

        # 

        # LABEL: BikeShopClerkText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_BICYCLE

        # Jump to z, .dontHaveBike
        self.HL = BikeShopClerkHowDoYouLikeYourBicycleText
        # self.PrintText()
        # Jump to .Done
        # .dontHaveBike

        self.B = BIKE_VOUCHER
        # self.IsItemInBag()
        # Jump to z, .dontHaveVoucher
        self.HL = BikeShopClerkOhThatsAVoucherText
        # self.PrintText()
        # 	lb bc, BICYCLE, 1

        # self.GiveItem()
        # Jump to nc, .BagFull
        self.A = BIKE_VOUCHER
        # 	ldh [hItemToRemoveID], a

        # 	farcall RemoveItemByID

        # 	SetEvent EVENT_GOT_BICYCLE

        self.HL = BikeShopExchangedVoucherText
        # self.PrintText()
        # Jump to .Done
        # .BagFull

        self.HL = BikeShopBagFullText
        # self.PrintText()
        # Jump to .Done
        # .dontHaveVoucher

        self.HL = BikeShopClerkWelcomeText
        # self.PrintText()
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 0x1
        # 	ld [wMaxMenuItem], a

        self.A = 0x2
        # 	ld [wTopMenuItemY], a

        self.A = 0x1
        # 	ld [wTopMenuItemX], a

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # 	hlcoord 0, 0

        self.B = 4
        self.C = 15
        # self.TextBoxBorder()
        # self.UpdateSprites()
        # 	hlcoord 2, 2

        self.DE = BikeShopMenuText
        # self.PlaceString()
        # 	hlcoord 8, 3

        self.DE = BikeShopMenuPrice
        # self.PlaceString()
        self.HL = BikeShopClerkDoYouLikeItText
        # self.PrintText()
        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, .cancel
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .cancel
        self.HL = BikeShopCantAffordText
        # self.PrintText()
        # .cancel

        self.HL = BikeShopComeAgainText
        # self.PrintText()
        # .Done

        # Jump to TextScriptEnd
        # 

        # LABEL: BikeShopMenuText
        # 	db   "BICYCLE"

        # 	next "CANCEL@"

        # 

        # LABEL: BikeShopMenuPrice
        # 	db "¥1000000@"

        # 

        # LABEL: BikeShopClerkWelcomeText
        # 	text_far _BikeShopClerkWelcomeText

        # 	text_end

        # 

        # LABEL: BikeShopClerkDoYouLikeItText
        # 	text_far _BikeShopClerkDoYouLikeItText

        # 	text_end

        # 

        # LABEL: BikeShopCantAffordText
        # 	text_far _BikeShopCantAffordText

        # 	text_end

        # 

        # LABEL: BikeShopClerkOhThatsAVoucherText
        # 	text_far _BikeShopClerkOhThatsAVoucherText

        # 	text_end

        # 

        # LABEL: BikeShopExchangedVoucherText
        # 	text_far _BikeShopExchangedVoucherText

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: BikeShopComeAgainText
        # 	text_far _BikeShopComeAgainText

        # 	text_end

        # 

        # LABEL: BikeShopClerkHowDoYouLikeYourBicycleText
        # 	text_far _BikeShopClerkHowDoYouLikeYourBicycleText

        # 	text_end

        # 

        # LABEL: BikeShopBagFullText
        # 	text_far _BikeShopBagFullText

        # 	text_end

        # 

        # LABEL: BikeShopMiddleAgedWomanText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _BikeShopMiddleAgedWomanText

        # 	text_end

        # 

        # LABEL: BikeShopYoungsterText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_BICYCLE

        self.HL = .CoolBikeText
        # Jump to nz, .gotBike
        self.HL = .TheseBikesAreExpensiveText
        # .gotBike

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .TheseBikesAreExpensiveText
        # 	text_far _BikeShopYoungsterTheseBikesAreExpensiveText

        # 	text_end

        # 

        # LABEL: .CoolBikeText
        # 	text_far _BikeShopYoungsterCoolBikeText

        # 	text_end


