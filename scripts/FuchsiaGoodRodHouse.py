class Z80_scripts_FuchsiaGoodRodHouse:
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
        # LABEL: FuchsiaGoodRodHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: FuchsiaGoodRodHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const FuchsiaGoodRodHouseFishingGuruText, TEXT_FUCHSIAGOODRODHOUSE_FISHING_GURU

        # 

        # LABEL: FuchsiaGoodRodHouseFishingGuruText
        # 	text_asm

        self.A = [wStatusFlags1]
        # 	bit BIT_GOT_GOOD_ROD, a

        # Jump to nz, .got_item
        self.HL = .Text
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .refused
        # 	lb bc, GOOD_ROD, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = wStatusFlags1
        # 	set BIT_GOT_GOOD_ROD, [hl]

        self.HL = .ReceivedGoodRodText
        # Jump to .done
        # .bag_full

        self.HL = .NoRoomText
        # Jump to .done
        # .refused

        self.HL = .ThatsSoDisappointingText
        # Jump to .done
        # .got_item

        self.HL = .HowAreTheFishText
        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _FuchsiaGoodRodHouseFishingGuruText

        # 	text_end

        # 

        # LABEL: .ReceivedGoodRodText
        # 	text_far _FuchsiaGoodRodHouseFishingGuruReceivedGoodRodText

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .UnusedText
        # 	para "つり　こそ"

        # 	line "おとこの　ロマン　だ！"

        # 

        # 	para "へぼいつりざおは"

        # 	line "コイキングしか　つれ　なんだが"

        # 	line "この　いいつりざおなら"

        # 	line "もっと　いいもんが　つれるんじゃ！"

        # 	done

        # 

        # LABEL: .ThatsSoDisappointingText
        # 	text_far _FuchsiaGoodRodHouseFishingGuruThatsSoDisappointingText

        # 	text_end

        # 

        # LABEL: .HowAreTheFishText
        # 	text_far _FuchsiaGoodRodHouseFishingGuruHowAreTheFishText

        # 	text_end

        # 

        # LABEL: .NoRoomText
        # 	text_far _FuchsiaGoodRodHouseFishingGuruNoRoomText

        # 	text_end


