class Z80_scripts_Route16FlyHouse:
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
        # LABEL: Route16FlyHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: Route16FlyHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const Route16FlyHouseBrunetteGirlText, TEXT_ROUTE16FLYHOUSE_BRUNETTE_GIRL

        # 	dw_const Route16FlyHouseFearowText,       TEXT_ROUTE16FLYHOUSE_FEAROW

        # 

        # LABEL: Route16FlyHouseBrunetteGirlText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_HM02

        self.HL = .HM02ExplanationText
        # Jump to nz, .got_item
        self.HL = .Text
        # self.PrintText()
        # 	lb bc, HM_FLY, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        # 	SetEvent EVENT_GOT_HM02

        self.HL = .ReceivedHM02Text
        # Jump to .got_item
        # .bag_full

        self.HL = .HM02NoRoomText
        # .got_item

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _Route16FlyHouseBrunetteGirlText

        # 	text_end

        # 

        # LABEL: .ReceivedHM02Text
        # 	text_far _Route16FlyHouseBrunetteGirlReceivedHM02Text

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: .HM02ExplanationText
        # 	text_far _Route16FlyHouseBrunetteGirlHM02ExplanationText

        # 	text_end

        # 

        # LABEL: .HM02NoRoomText
        # 	text_far _Route16FlyHouseBrunetteGirlHM02NoRoomText

        # 	text_end

        # 

        # LABEL: Route16FlyHouseFearowText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = FEAROW
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _Route16FlyHouseFearowText

        # 	text_end


