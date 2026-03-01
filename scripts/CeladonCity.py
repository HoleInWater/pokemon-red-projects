class Z80_scripts_CeladonCity:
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
        # LABEL: CeladonCity_Script
        # self.EnableAutoTextBoxDrawing()
        # 	ResetEvents EVENT_1B8, EVENT_1BF

        # 	ResetEvent EVENT_67F

        return
        # 

        # LABEL: CeladonCity_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonCityLittleGirlText,        TEXT_CELADONCITY_LITTLE_GIRL

        # 	dw_const CeladonCityGramps1Text,           TEXT_CELADONCITY_GRAMPS1

        # 	dw_const CeladonCityGirlText,              TEXT_CELADONCITY_GIRL

        # 	dw_const CeladonCityGramps2Text,           TEXT_CELADONCITY_GRAMPS2

        # 	dw_const CeladonCityGramps3Text,           TEXT_CELADONCITY_GRAMPS3

        # 	dw_const CeladonCityFisherText,            TEXT_CELADONCITY_FISHER

        # 	dw_const CeladonCityPoliwrathText,         TEXT_CELADONCITY_POLIWRATH

        # 	dw_const CeladonCityRocket1Text,           TEXT_CELADONCITY_ROCKET1

        # 	dw_const CeladonCityRocket2Text,           TEXT_CELADONCITY_ROCKET2

        # 	dw_const CeladonCityTrainerTips1Text,      TEXT_CELADONCITY_TRAINER_TIPS1

        # 	dw_const CeladonCitySignText,              TEXT_CELADONCITY_SIGN

        # 	dw_const PokeCenterSignText,               TEXT_CELADONCITY_POKECENTER_SIGN

        # 	dw_const CeladonCityGymSignText,           TEXT_CELADONCITY_GYM_SIGN

        # 	dw_const CeladonCityMansionSignText,       TEXT_CELADONCITY_MANSION_SIGN

        # 	dw_const CeladonCityDeptStoreSignText,     TEXT_CELADONCITY_DEPTSTORE_SIGN

        # 	dw_const CeladonCityTrainerTips2Text,      TEXT_CELADONCITY_TRAINER_TIPS2

        # 	dw_const CeladonCityPrizeExchangeSignText, TEXT_CELADONCITY_PRIZEEXCHANGE_SIGN

        # 	dw_const CeladonCityGameCornerSignText,    TEXT_CELADONCITY_GAMECORNER_SIGN

        # 

        # LABEL: CeladonCityLittleGirlText
        # 	text_far _CeladonCityLittleGirlText

        # 	text_end

        # 

        # LABEL: CeladonCityGramps1Text
        # 	text_far _CeladonCityGramps1Text

        # 	text_end

        # 

        # LABEL: CeladonCityGirlText
        # 	text_far _CeladonCityGirlText

        # 	text_end

        # 

        # LABEL: CeladonCityGramps2Text
        # 	text_far _CeladonCityGramps2Text

        # 	text_end

        # 

        # LABEL: CeladonCityGramps3Text
        # 	text_asm

        # 	CheckEvent EVENT_GOT_TM41

        # Jump to nz, .gotTM41
        self.HL = .Text
        # self.PrintText()
        # 	lb bc, TM_SOFTBOILED, 1

        # self.GiveItem()
        # Jump to c, .Success
        self.HL = .TM41NoRoomText
        # self.PrintText()
        # Jump to .Done
        # .Success

        self.HL = .ReceivedTM41Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_TM41

        # Jump to .Done
        # .gotTM41

        self.HL = .TM41ExplanationText
        # self.PrintText()
        # .Done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _CeladonCityGramps3Text

        # 	text_end

        # 

        # LABEL: .ReceivedTM41Text
        # 	text_far _CeladonCityGramps3ReceivedTM41Text

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .TM41ExplanationText
        # 	text_far _CeladonCityGramps3TM41ExplanationText

        # 	text_end

        # 

        # LABEL: .TM41NoRoomText
        # 	text_far _CeladonCityGramps3TM41NoRoomText

        # 	text_end

        # 

        # LABEL: CeladonCityFisherText
        # 	text_far _CeladonCityFisherText

        # 	text_end

        # 

        # LABEL: CeladonCityPoliwrathText
        # 	text_far _CeladonCityPoliwrathText

        # 	text_asm

        self.A = 0xPOLIWRAT
        # self.PlayCry()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeladonCityRocket1Text
        # 	text_far _CeladonCityRocket1Text

        # 	text_end

        # 

        # LABEL: CeladonCityRocket2Text
        # 	text_far _CeladonCityRocket2Text

        # 	text_end

        # 

        # LABEL: CeladonCityTrainerTips1Text
        # 	text_far _CeladonCityTrainerTips1Text

        # 	text_end

        # 

        # LABEL: CeladonCitySignText
        # 	text_far _CeladonCitySignText

        # 	text_end

        # 

        # LABEL: CeladonCityGymSignText
        # 	text_far _CeladonCityGymSignText

        # 	text_end

        # 

        # LABEL: CeladonCityMansionSignText
        # 	text_far _CeladonCityMansionSignText

        # 	text_end

        # 

        # LABEL: CeladonCityDeptStoreSignText
        # 	text_far _CeladonCityDeptStoreSignText

        # 	text_end

        # 

        # LABEL: CeladonCityTrainerTips2Text
        # 	text_far _CeladonCityTrainerTips2Text

        # 	text_end

        # 

        # LABEL: CeladonCityPrizeExchangeSignText
        # 	text_far _CeladonCityPrizeExchangeSignText

        # 	text_end

        # 

        # LABEL: CeladonCityGameCornerSignText
        # 	text_far _CeladonCityGameCornerSignText

        # 	text_end


