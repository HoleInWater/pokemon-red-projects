class Z80_text_NameRatersHouse:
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
        # LABEL: _NameRatersHouseNameRaterWantMeToRateText:
        # 	text "Hello, hello!"

        # 	line "I am the official"

        # 	cont "NAME RATER!"

        # 

        # 	para "Want me to rate"

        # 	line "the nicknames of"

        # 	cont "your #MON?"

        # 	done

        # 

        # LABEL: _NameRatersHouseNameRaterWhichPokemonText:
        # 	text "Which #MON"

        # 	line "should I look at?"

        # 	prompt

        # 

        # LABEL: _NameRatersHouseNameRaterGiveItANiceNameText:
        # 	text_ram wNameBuffer

        # 	text ", is it?"

        # 	line "That is a decent"

        # 	cont "nickname!"

        # 

        # 	para "But, would you"

        # 	line "like me to give"

        # 	cont "it a nicer name?"

        # 

        # 	para "How about it?"

        # 	done

        # 

        # LABEL: _NameRatersHouseNameRaterWhatShouldWeNameItText:
        # 	text "Fine! What should"

        # 	line "we name it?"

        # 	prompt

        # 

        # LABEL: _NameRatersHouseNameRaterPokemonHasBeenRenamedText:
        # 	text "OK! This #MON"

        # 	line "has been renamed"

        # 	cont "@"

        # 	text_ram wBuffer

        # 	text "!"

        # 

        # 	para "That's a better"

        # 	line "name than before!"

        # 	done

        # 

        # LABEL: _NameRatersHouseNameRaterComeAnyTimeYouLikeText:
        # 	text "Fine! Come any"

        # 	line "time you like!"

        # 	done

        # 

        # LABEL: _NameRatersHouseNameRaterATrulyImpeccableNameText:
        # 	text_ram wNameBuffer

        # 	text ", is it?"

        # 	line "That is a truly"

        # 	cont "impeccable name!"

        # 

        # 	para "Take good care of"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text "!"

        # 	done


