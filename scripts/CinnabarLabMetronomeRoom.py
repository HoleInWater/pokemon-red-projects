class Z80_scripts_CinnabarLabMetronomeRoom:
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
        # LABEL: CinnabarLabMetronomeRoom_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CinnabarLabMetronomeRoom_TextPointers
        # 	def_text_pointers

        # 	dw_const CinnabarLabMetronomeRoomScientist1Text, TEXT_CINNABARLABMETRONOMEROOM_SCIENTIST1

        # 	dw_const CinnabarLabMetronomeRoomScientist2Text, TEXT_CINNABARLABMETRONOMEROOM_SCIENTIST2

        # 	dw_const CinnabarLabMetronomeRoomPCText,         TEXT_CINNABARLABMETRONOMEROOM_PC_KEYBOARD

        # 	dw_const CinnabarLabMetronomeRoomPCText,         TEXT_CINNABARLABMETRONOMEROOM_PC_MONITOR

        # 	dw_const CinnabarLabMetronomeRoomAmberPipeText,  TEXT_CINNABARLABMETRONOMEROOM_AMBER_PIPE

        # 

        # LABEL: CinnabarLabMetronomeRoomScientist1Text
        # 	text_asm

        # 	CheckEvent EVENT_GOT_TM35

        # Jump to nz, .got_item
        self.HL = .Text
        # self.PrintText()
        # 	lb bc, TM_METRONOME, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .ReceivedTM35Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_TM35

        # Jump to .done
        # .bag_full

        self.HL = .TM35NoRoomText
        # self.PrintText()
        # Jump to .done
        # .got_item

        self.HL = .TM35ExplanationText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _CinnabarLabMetronomeRoomScientist1Text

        # 	text_end

        # 

        # LABEL: .ReceivedTM35Text
        # 	text_far _CinnabarLabMetronomeRoomScientist1ReceivedTM35Text

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .TM35ExplanationText
        # 	text_far _CinnabarLabMetronomeRoomScientist1TM35ExplanationText

        # 	text_end

        # 

        # LABEL: .TM35NoRoomText
        # 	text_far _CinnabarLabMetronomeRoomScientist1TM35NoRoomText

        # 	text_end

        # 

        # LABEL: CinnabarLabMetronomeRoomScientist2Text
        # 	text_far _CinnabarLabMetronomeRoomScientist2Text

        # 	text_end

        # 

        # LABEL: CinnabarLabMetronomeRoomPCText
        # 	text_far _CinnabarLabMetronomeRoomPCText

        # 	text_end

        # 

        # LABEL: CinnabarLabMetronomeRoomAmberPipeText
        # 	text_far _CinnabarLabMetronomeRoomAmberPipeText

        # 	text_end


