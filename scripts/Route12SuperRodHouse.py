class Z80_scripts_Route12SuperRodHouse:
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
        # LABEL: Route12SuperRodHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: Route12SuperRodHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const Route12SuperRodHouseFishingGuruText, TEXT_ROUTE12SUPERRODHOUSE_FISHING_GURU

        # 

        # LABEL: Route12SuperRodHouseFishingGuruText
        # 	text_asm

        self.A = [wStatusFlags1]
        # 	bit BIT_GOT_SUPER_ROD, a

        # Jump to nz, .got_item
        self.HL = .DoYouLikeToFishText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .refused
        # 	lb bc, SUPER_ROD, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = wStatusFlags1
        # 	set BIT_GOT_SUPER_ROD, [hl]

        self.HL = .ReceivedSuperRodText
        # Jump to .done
        # .bag_full

        self.HL = .NoRoomText
        # Jump to .done
        # .refused

        self.HL = .ThatsDisappointingText
        # Jump to .done
        # .got_item

        self.HL = .TryFishingText
        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .DoYouLikeToFishText
        # 	text_far _Route12SuperRodHouseFishingGuruDoYouLikeToFishText

        # 	text_end

        # 

        # LABEL: .ReceivedSuperRodText
        # 	text_far _Route12SuperRodHouseFishingGuruReceivedSuperRodText

        # 	sound_get_item_1

        # 	text_far _Route12SuperRodHouseFishingGuruFishingWayOfLifeText

        # 	text_end

        # 

        # LABEL: .ThatsDisappointingText
        # 	text_far _Route12SuperRodHouseFishingGuruThatsDisappointingText

        # 	text_end

        # 

        # LABEL: .TryFishingText
        # 	text_far _Route12SuperRodHouseFishingGuruTryFishingText

        # 	text_end

        # 

        # LABEL: .NoRoomText
        # 	text_far _Route12SuperRodHouseFishingGuruNoRoomText

        # 	text_end


