class Z80_text_PokemonFanClub:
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
        # LABEL: _PokemonFanClubPikachuFanNormalText:
        # 	text "Won't you admire"

        # 	line "my PIKACHU's"

        # 	cont "adorable tail?"

        # 	done

        # 

        # LABEL: _PokemonFanClubPikachuFanBetterText:
        # 	text "Humph! My PIKACHU"

        # 	line "is twice as cute"

        # 	cont "as that one!"

        # 	done

        # 

        # LABEL: _PokemonFanClubSeelFanNormalText:
        # 	text "I just love my"

        # 	line "SEEL!"

        # 

        # 	para "It squeals when I"

        # 	line "hug it!"

        # 	done

        # 

        # LABEL: _PokemonFanClubSeelFanBetterText:
        # 	text "Oh dear!"

        # 

        # 	para "My SEEL is far"

        # 	line "more attractive!"

        # 	done

        # 

        # LABEL: _PokemonFanClubPikachuText:
        # 	text "PIKACHU: Chu!"

        # 	line "Pikachu!"

        # 	done

        # 

        # LABEL: _PokemonFanClubSeelText:
        # 	text "SEEL: Kyuoo!"

        # 	done

        # 

        # LABEL: _PokemonFanClubChairmanIntroText:
        # 	text "I chair the"

        # 	line "#MON Fan Club!"

        # 

        # 	para "I have collected"

        # 	line "over 100 #MON!"

        # 

        # 	para "I'm very fussy"

        # 	line "when it comes to"

        # 	cont "#MON!"

        # 

        # 	para "So..."

        # 

        # 	para "Did you come"

        # 	line "visit to hear"

        # 	cont "about my #MON?"

        # 	done

        # 

        # LABEL: _PokemonFanClubChairmanStoryText:
        # 	text "Good!"

        # 	line "Then listen up!"

        # 

        # 	para "My favorite"

        # 	line "RAPIDASH..."

        # 

        # 	para "It...cute..."

        # 	line "lovely...smart..."

        # 	cont "plus...amazing..."

        # 	cont "you think so?..."

        # 	cont "oh yes...it..."

        # 	cont "stunning..."

        # 	cont "kindly..."

        # 	cont "love it!"

        # 

        # 	para "Hug it...when..."

        # 	cont "sleeping...warm"

        # 	cont "and cuddly..."

        # 	cont "spectacular..."

        # 	cont "ravishing..."

        # 	cont "...Oops! Look at"

        # 	cont "the time! I kept"

        # 	cont "you too long!"

        # 

        # 	para "Thanks for hearing"

        # 	line "me out! I want"

        # 	cont "you to have this!"

        # 	prompt

        # 

        # LABEL: _PokemonFanClubReceivedBikeVoucherText:
        # 	text "<PLAYER> received"

        # 	line "a @"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _PokemonFanClubExplainBikeVoucherText:
        # 	text_start

        # 

        # 	para "Exchange that for"

        # 	line "a BICYCLE!"

        # 

        # 	para "Don't worry, my"

        # 	line "FEAROW will FLY"

        # 	cont "me anywhere!"

        # 

        # 	para "So, I don't need a"

        # 	line "BICYCLE!"

        # 

        # 	para "I hope you like"

        # 	line "cycling!"

        # 	done

        # 

        # LABEL: _PokemonFanClubNoStoryText:
        # 	text "Oh. Come back"

        # 	line "when you want to"

        # 	cont "hear my story!"

        # 	done

        # 

        # LABEL: _PokemonFanClubChairFinalText:
        # 	text "Hello, <PLAYER>!"

        # 

        # 	para "Did you come see"

        # 	line "me about my"

        # 	cont "#MON again?"

        # 

        # 	para "No? Too bad!"

        # 	done

        # 

        # LABEL: _PokemonFanClubBagFullText:
        # 	text "Make room for"

        # 	line "this!"

        # 	done

        # 

        # LABEL: _PokemonFanClubReceptionistText:
        # 	text "Our Chairman is"

        # 	line "very vocal about"

        # 	cont "#MON."

        # 	done

        # 

        # LABEL: _PokemonFanClubSign1Text:
        # 	text "Let's all listen"

        # 	line "politely to other"

        # 	cont "trainers!"

        # 	done

        # 

        # LABEL: _PokemonFanClubSign2Text:
        # 	text "If someone brags,"

        # 	line "brag right back!"

        # 	done


