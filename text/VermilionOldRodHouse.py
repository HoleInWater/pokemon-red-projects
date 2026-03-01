class Z80_text_VermilionOldRodHouse:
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
        # LABEL: _VermilionOldRodHouseFishingGuruDoYouLikeToFishText:
        # 	text "I'm the FISHING"

        # 	line "GURU!"

        # 

        # 	para "I simply Looove"

        # 	line "fishing!"

        # 

        # 	para "Do you like to"

        # 	line "fish?"

        # 	done

        # 

        # LABEL: _VermilionOldRodHouseFishingGuruTakeThisText:
        # 	text "Grand! I like"

        # 	line "your style!"

        # 

        # 	para "Take this and"

        # 	line "fish, young one!"

        # 

        # 	para "<PLAYER> received"

        # 	line "an @"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _VermilionOldRodHouseFishingGuruFishingIsAWayOfLifeText:
        # 	text_start

        # 

        # 	para "Fishing is a way"

        # 	line "of life!"

        # 

        # 	para "From the seas to"

        # 	line "rivers, go out"

        # 	cont "and land the big"

        # 	cont "one, young one!"

        # 	done

        # 

        # LABEL: _VermilionOldRodHouseFishingGuruThatsSoDisappointingText:
        # 	text "Oh... That's so"

        # 	line "disappointing..."

        # 	done

        # 

        # LABEL: _VermilionOldRodHouseFishingGuruHowAreTheFishBitingText:
        # 	text "Hello there,"

        # 	line "<PLAYER>!"

        # 

        # 	para "How are the fish"

        # 	line "biting?"

        # 	done

        # 

        # LABEL: _VermilionOldRodHouseFishingGuruNoRoomText:
        # 	text "Oh no!"

        # 

        # 	para "You have no room"

        # 	line "for my gift!"

        # 	done


