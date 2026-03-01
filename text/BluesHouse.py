class Z80_text_BluesHouse:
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
        # LABEL: _BluesHouseDaisyRivalAtLabText:
        # 	text "Hi <PLAYER>!"

        # 	line "<RIVAL> is out at"

        # 	cont "Grandpa's lab."

        # 	done

        # 

        # LABEL: _BluesHouseDaisyOfferMapText:
        # 	text "Grandpa asked you"

        # 	line "to run an errand?"

        # 	cont "Here, this will"

        # 	cont "help you!"

        # 	prompt

        # 

        # LABEL: _GotMapText:
        # 	text "<PLAYER> got a"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _BluesHouseDaisyBagFullText:
        # 	text "You have too much"

        # 	line "stuff with you."

        # 	done

        # 

        # LABEL: _BluesHouseDaisyUseMapText:
        # 	text "Use the TOWN MAP"

        # 	line "to find out where"

        # 	cont "you are."

        # 	done

        # 

        # LABEL: _BluesHouseDaisyWalkingText:
        # 	text "#MON are living"

        # 	line "things! If they"

        # 	cont "get tired, give"

        # 	cont "them a rest!"

        # 	done

        # 

        # LABEL: _BluesHouseTownMapText:
        # 	text "It's a big map!"

        # 	line "This is useful!"

        # 	done


