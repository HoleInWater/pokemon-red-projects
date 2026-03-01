class Z80_scripts_MrPsychicsHouse:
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
        # LABEL: MrPsychicsHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: MrPsychicsHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const MrPsychicsHouseMrPsychicText, TEXT_MRPSYCHICSHOUSE_MR_PSYCHIC

        # 

        # LABEL: MrPsychicsHouseMrPsychicText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_TM29

        # Jump to nz, .got_item
        self.HL = .YouWantedThisText
        # self.PrintText()
        # 	lb bc, TM_PSYCHIC_M, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .ReceivedTM29Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_TM29

        # Jump to .done
        # .bag_full

        self.HL = .TM29NoRoomText
        # self.PrintText()
        # Jump to .done
        # .got_item

        self.HL = .TM29ExplanationText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .YouWantedThisText
        # 	text_far _MrPsychicsHouseMrPsychicYouWantedThisText

        # 	text_end

        # 

        # LABEL: .ReceivedTM29Text
        # 	text_far _MrPsychicsHouseMrPsychicReceivedTM29Text

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .TM29ExplanationText
        # 	text_far _MrPsychicsHouseMrPsychicTM29ExplanationText

        # 	text_end

        # 

        # LABEL: .TM29NoRoomText
        # 	text_far _MrPsychicsHouseMrPsychicTM29NoRoomText

        # 	text_end


