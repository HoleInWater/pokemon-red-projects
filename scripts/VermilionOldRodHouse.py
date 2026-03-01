class Z80_scripts_VermilionOldRodHouse:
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
        # LABEL: VermilionOldRodHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: VermilionOldRodHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const VermilionOldRodHouseFishingGuruText, TEXT_VERMILIONOLDRODHOUSE_FISHING_GURU

        # 

        # LABEL: VermilionOldRodHouseFishingGuruText
        # 	text_asm

        self.A = [wStatusFlags1]
        # 	bit BIT_GOT_OLD_ROD, a

        # Jump to nz, .got_old_rod
        self.HL = .DoYouLikeToFishText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .refused
        # 	lb bc, OLD_ROD, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = wStatusFlags1
        # 	set BIT_GOT_OLD_ROD, [hl]

        self.HL = .TakeThisText
        # Jump to .print_text
        # .bag_full

        self.HL = .NoRoomText
        # Jump to .print_text
        # .refused

        self.HL = .ThatsSoDisappointingText
        # Jump to .print_text
        # .got_old_rod

        self.HL = .HowAreTheFishBitingText
        # .print_text

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .DoYouLikeToFishText
        # 	text_far _VermilionOldRodHouseFishingGuruDoYouLikeToFishText

        # 	text_end

        # 

        # LABEL: .TakeThisText
        # 	text_far _VermilionOldRodHouseFishingGuruTakeThisText

        # 	sound_get_item_1

        # 	text_far _VermilionOldRodHouseFishingGuruFishingIsAWayOfLifeText

        # 	text_end

        # 

        # LABEL: .ThatsSoDisappointingText
        # 	text_far _VermilionOldRodHouseFishingGuruThatsSoDisappointingText

        # 	text_end

        # 

        # LABEL: .HowAreTheFishBitingText
        # 	text_far _VermilionOldRodHouseFishingGuruHowAreTheFishBitingText

        # 	text_end

        # 

        # LABEL: .NoRoomText
        # 	text_far _VermilionOldRodHouseFishingGuruNoRoomText

        # 	text_end


