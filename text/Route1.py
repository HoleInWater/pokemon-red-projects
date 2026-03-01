class Z80_text_Route1:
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
        # LABEL: _Route1Youngster1MartSampleText:
        # 	text "Hi! I work at a"

        # 	line "#MON MART."

        # 

        # 	para "It's a convenient"

        # 	line "shop, so please"

        # 	cont "visit us in"

        # 	cont "VIRIDIAN CITY."

        # 

        # 	para "I know, I'll give"

        # 	line "you a sample!"

        # 	cont "Here you go!"

        # 	prompt

        # 

        # LABEL: _Route1Youngster1GotPotionText:
        # 	text "<PLAYER> got"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _Route1Youngster1AlsoGotPokeballsText:
        # 	text "We also carry"

        # 	line "# BALLs for"

        # 	cont "catching #MON!"

        # 	done

        # 

        # LABEL: _Route1Youngster1NoRoomText:
        # 	text "You have too much"

        # 	line "stuff with you!"

        # 	done

        # 

        # LABEL: _Route1Youngster2Text:
        # 	text "See those ledges"

        # 	line "along the road?"

        # 

        # 	para "It's a bit scary,"

        # 	line "but you can jump"

        # 	cont "from them."

        # 

        # 	para "You can get back"

        # 	line "to PALLET TOWN"

        # 	cont "quicker that way."

        # 	done

        # 

        # LABEL: _Route1SignText:
        # 	text "ROUTE 1"

        # 	line "PALLET TOWN -"

        # 	cont "VIRIDIAN CITY"

        # 	done


