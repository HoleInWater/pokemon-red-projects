class Z80_text_pokedex_ratings:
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
        # LABEL: _DexCompletionText:
        # 	text "#DEX comp-"

        # 	line "letion is:"

        # 

        # 	para "@"

        # 	text_decimal hDexRatingNumMonsSeen, 1, 3

        # 	text " #MON seen"

        # 	line "@"

        # 	text_decimal hDexRatingNumMonsOwned, 1, 3

        # 	text " #MON owned"

        # 

        # 	para "PROF.OAK's"

        # 	line "Rating:"

        # 	prompt

        # 

        # LABEL: _DexRatingText_Own0To9:
        # 	text "You still have"

        # 	line "lots to do."

        # 	cont "Look for #MON"

        # 	cont "in grassy areas!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own10To19:
        # 	text "You're on the"

        # 	line "right track! "

        # 	cont "Get a FLASH HM"

        # 	cont "from my AIDE!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own20To29:
        # 	text "You still need"

        # 	line "more #MON!"

        # 	cont "Try to catch"

        # 	cont "other species!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own30To39:
        # 	text "Good, you're"

        # 	line "trying hard!"

        # 	cont "Get an ITEMFINDER"

        # 	cont "from my AIDE!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own40To49:
        # 	text "Looking good!"

        # 	line "Go find my AIDE"

        # 	cont "when you get 50!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own50To59:
        # 	text "You finally got at"

        # 	line "least 50 species!"

        # 	cont "Be sure to get"

        # 	cont "EXP.ALL from my"

        # 	cont "AIDE!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own60To69:
        # 	text "Ho! This is geting"

        # 	line "even better!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own70To79:
        # 	text "Very good!"

        # 	line "Go fish for some"

        # 	cont "marine #MON!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own80To89:
        # 	text "Wonderful!"

        # 	line "Do you like to"

        # 	cont "collect things?"

        # 	done

        # 

        # LABEL: _DexRatingText_Own90To99:
        # 	text "I'm impressed!"

        # 	line "It must have been"

        # 	cont "difficult to do!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own100To109:
        # 	text "You finally got at"

        # 	line "least 100 species!"

        # 	cont "I can't believe"

        # 	cont "how good you are!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own110To119:
        # 	text "You even have the"

        # 	line "evolved forms of"

        # 	cont "#MON! Super!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own120To129:
        # 	text "Excellent! Trade"

        # 	line "with friends to"

        # 	cont "get some more!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own130To139:
        # 	text "Outstanding!"

        # 	line "You've become a"

        # 	cont "real pro at this!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own140To149:
        # 	text "I have nothing"

        # 	line "left to say!"

        # 	cont "You're the"

        # 	cont "authority now!"

        # 	done

        # 

        # LABEL: _DexRatingText_Own150To151:
        # 	text "Your #DEX is"

        # 	line "entirely complete!"

        # 	cont "Congratulations!"

        # 	done


