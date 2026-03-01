class Z80_scripts_CeruleanBadgeHouse:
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
        # LABEL: CeruleanBadgeHouse_Script
        self.A = 1 << BIT_NO_AUTO_TEXT_BOX
        # 	ld [wAutoTextBoxDrawingControl], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        return
        # 

        # LABEL: CeruleanBadgeHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const CeruleanBadgeHouseMiddleAgedManText, TEXT_CERULEANBADGEHOUSE_MIDDLE_AGED_MAN

        # 

        # LABEL: CeruleanBadgeHouseMiddleAgedManText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wListScrollOffset], a

        # .loop

        self.HL = .WhichBadgeText
        # self.PrintText()
        self.HL = .BadgeItemList
        # self.LoadItemList()
        self.HL = wItemList
        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        self.A = 0
        # 	ld [wPrintItemPrices], a

        # 	ld [wMenuItemToSwap], a

        self.A = SPECIALLISTMENU
        # 	ld [wListMenuID], a

        # self.DisplayListMenuID()
        # Jump to c, .done
        self.HL = CeruleanBadgeHouseBadgeTextPointers
        self.A = [wCurItem]
        self.A = (self.A - BOULDERBADGE) & 0xFF
        # 	add a

        self.D = 0x0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # self.PrintText()
        # Jump to .loop
        # .done

        self.A = 0
        # 	ld [wListScrollOffset], a

        self.HL = .VisitAnyTimeText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .BadgeItemList
        # 	db NUM_BADGES ; #

        # 	table_width 1

        # 	db BOULDERBADGE

        # 	db CASCADEBADGE

        # 	db THUNDERBADGE

        # 	db RAINBOWBADGE

        # 	db SOULBADGE

        # 	db MARSHBADGE

        # 	db VOLCANOBADGE

        # 	db EARTHBADGE

        # 	assert_table_length NUM_BADGES

        # 	db -1 ; end

        # 

        # LABEL: .Text
        # 	text_far _CeruleanBadgeHouseMiddleAgedManText

        # 	text_end

        # 

        # LABEL: .WhichBadgeText
        # 	text_far _CeruleanBadgeHouseMiddleAgedManWhichBadgeText

        # 	text_end

        # 

        # LABEL: .VisitAnyTimeText
        # 	text_far _CeruleanBadgeHouseMiddleAgedManVisitAnyTimeText

        # 	text_end

        # 

        # LABEL: CeruleanBadgeHouseBadgeTextPointers
        # 	table_width 2

        # 	dw CeruleanBadgeHouseBoulderBadgeText

        # 	dw CeruleanBadgeHouseCascadeBadgeText

        # 	dw CeruleanBadgeHouseThunderBadgeText

        # 	dw CeruleanBadgeHouseRainbowBadgeText

        # 	dw CeruleanBadgeHouseSoulBadgeText

        # 	dw CeruleanBadgeHouseMarshBadgeText

        # 	dw CeruleanBadgeHouseVolcanoBadgeText

        # 	dw CeruleanBadgeHouseEarthBadgeText

        # 	assert_table_length NUM_BADGES

        # 

        # LABEL: CeruleanBadgeHouseBoulderBadgeText
        # 	text_far _CeruleanBadgeHouseBoulderBadgeText

        # 	text_end

        # 

        # LABEL: CeruleanBadgeHouseCascadeBadgeText
        # 	text_far _CeruleanBadgeHouseCascadeBadgeText

        # 	text_end

        # 

        # LABEL: CeruleanBadgeHouseThunderBadgeText
        # 	text_far _CeruleanBadgeHouseThunderBadgeText

        # 	text_end

        # 

        # LABEL: CeruleanBadgeHouseRainbowBadgeText
        # 	text_far _CeruleanBadgeHouseRainbowBadgeText

        # 	text_end

        # 

        # LABEL: CeruleanBadgeHouseSoulBadgeText
        # 	text_far _CeruleanBadgeHouseSoulBadgeText

        # 	text_end

        # 

        # LABEL: CeruleanBadgeHouseMarshBadgeText
        # 	text_far _CeruleanBadgeHouseMarshBadgeText

        # 	text_end

        # 

        # LABEL: CeruleanBadgeHouseVolcanoBadgeText
        # 	text_far _CeruleanBadgeHouseVolcanoBadgeText

        # 	text_end

        # 

        # LABEL: CeruleanBadgeHouseEarthBadgeText
        # 	text_far _CeruleanBadgeHouseEarthBadgeText

        # 	text_end


