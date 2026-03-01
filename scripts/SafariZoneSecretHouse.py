class Z80_scripts_SafariZoneSecretHouse:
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
        # LABEL: SafariZoneSecretHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SafariZoneSecretHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const SafariZoneSecretHouseFishingGuruText, TEXT_SAFARIZONESECRETHOUSE_FISHING_GURU

        # 

        # LABEL: SafariZoneSecretHouseFishingGuruText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_HM03

        # Jump to nz, .got_item
        self.HL = .YouHaveWonText
        # self.PrintText()
        # 	lb bc, HM_SURF, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .ReceivedHM03Text
        # self.PrintText()
        # 	SetEvent EVENT_GOT_HM03

        # Jump to .done
        # .bag_full

        self.HL = .HM03NoRoomText
        # self.PrintText()
        # Jump to .done
        # .got_item

        self.HL = .HM03ExplanationText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .YouHaveWonText
        # 	text_far _SafariZoneSecretHouseFishingGuruYouHaveWonText

        # 	text_end

        # 

        # LABEL: .ReceivedHM03Text
        # 	text_far _SafariZoneSecretHouseFishingGuruReceivedHM03Text

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .HM03ExplanationText
        # 	text_far _SafariZoneSecretHouseFishingGuruHM03ExplanationText

        # 	text_end

        # 

        # LABEL: .HM03NoRoomText
        # 	text_far _SafariZoneSecretHouseFishingGuruHM03NoRoomText

        # 	text_end


