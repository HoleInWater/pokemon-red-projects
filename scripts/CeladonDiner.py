class Z80_scripts_CeladonDiner:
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
        # LABEL: CeladonDiner_Script
        # self.EnableAutoTextBoxDrawing()
        return
        # 

        # LABEL: CeladonDiner_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonDinerCookText,            TEXT_CELADONDINER_COOK

        # 	dw_const CeladonDinerMiddleAgedWomanText, TEXT_CELADONDINER_MIDDLE_AGED_WOMAN

        # 	dw_const CeladonDinerMiddleAgedManText,   TEXT_CELADONDINER_MIDDLE_AGED_MAN

        # 	dw_const CeladonDinerFisherText,          TEXT_CELADONDINER_FISHER

        # 	dw_const CeladonDinerGymGuideText,        TEXT_CELADONDINER_GYM_GUIDE

        # 

        # LABEL: CeladonDinerCookText
        # 	text_far _CeladonDinerCookText

        # 	text_end

        # 

        # LABEL: CeladonDinerMiddleAgedWomanText
        # 	text_far _CeladonDinerMiddleAgedWomanText

        # 	text_end

        # 

        # LABEL: CeladonDinerMiddleAgedManText
        # 	text_far _CeladonDinerMiddleAgedManText

        # 	text_end

        # 

        # LABEL: CeladonDinerFisherText
        # 	text_far _CeladonDinerFisherText

        # 	text_end

        # 

        # LABEL: CeladonDinerGymGuideText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_COIN_CASE

        # Jump to nz, .got_item
        self.HL = .ImFlatOutBustedText
        # self.PrintText()
        # 	lb bc, COIN_CASE, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        # 	SetEvent EVENT_GOT_COIN_CASE

        self.HL = .ReceivedCoinCaseText
        # self.PrintText()
        # Jump to .done
        # .bag_full

        self.HL = .CoinCaseNoRoomText
        # self.PrintText()
        # Jump to .done
        # .got_item

        self.HL = .WinItBackText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .ImFlatOutBustedText
        # 	text_far _CeladonDinerGymGuideImFlatOutBustedText

        # 	text_end

        # 

        # LABEL: .ReceivedCoinCaseText
        # 	text_far _CeladonDinerGymGuideReceivedCoinCaseText

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: .CoinCaseNoRoomText
        # 	text_far _CeladonDinerGymGuideCoinCaseNoRoomText

        # 	text_end

        # 

        # LABEL: .WinItBackText
        # 	text_far _CeladonDinerGymGuideWinItBackText

        # 	text_end


