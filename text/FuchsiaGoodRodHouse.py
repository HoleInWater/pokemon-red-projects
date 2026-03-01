class Z80_text_FuchsiaGoodRodHouse:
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
        # LABEL: _FuchsiaGoodRodHouseFishingGuruText:
        # 	text "I'm the FISHING"

        # 	line "GURU's older"

        # 	cont "brother!"

        # 

        # 	para "I simply Looove"

        # 	line "fishing!"

        # 

        # 	para "Do you like to"

        # 	line "fish?"

        # 	done

        # 

        # LABEL: _FuchsiaGoodRodHouseFishingGuruReceivedGoodRodText:
        # 	text "Grand! I like"

        # 	line "your style!"

        # 

        # 	para "Take this and"

        # 	line "fish, young one!"

        # 

        # 	para "<PLAYER> received"

        # 	line "a @"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _FuchsiaGoodRodHouseFishingGuruThatsSoDisappointingText:
        # 	text "Oh... That's so"

        # 	line "disappointing..."

        # 	done

        # 

        # LABEL: _FuchsiaGoodRodHouseFishingGuruHowAreTheFishText:
        # 	text "Hello there,"

        # 	line "<PLAYER>!"

        # 

        # 	para "How are the fish"

        # 	line "biting?"

        # 	done

        # 

        # LABEL: _FuchsiaGoodRodHouseFishingGuruNoRoomText:
        # 	text "Oh no!"

        # 

        # 	para "You have no room"

        # 	line "for my gift!"

        # 	done


