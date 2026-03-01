class Z80_text_Route4:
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
        # LABEL: _Route4CooltrainerF1Text:
        # 	text "Ouch! I tripped"

        # 	line "over a rocky"

        # 	cont "#MON, GEODUDE!"

        # 	done

        # 

        # LABEL: _Route4CooltrainerF2BattleText:
        # 	text "I came to get my"

        # 	line "mushroom #MON!"

        # 	done

        # 

        # LABEL: _Route4CooltrainerF2EndBattleText:
        # 	text "Oh! My cute"

        # 	line "mushroom #MON!"

        # 	prompt

        # 

        # LABEL: _Route4CooltrainerF2AfterBattleText:
        # 	text "There might not"

        # 	line "be any more"

        # 	cont "mushrooms here."

        # 

        # 	para "I think I got"

        # 	line "them all."

        # 	done

        # 

        # LABEL: _Route4MtMoonSignText:
        # 	text "MT.MOON"

        # 	line "Tunnel Entrance"

        # 	done

        # 

        # LABEL: _Route4SignText:
        # 	text "ROUTE 4"

        # 	line "MT.MOON -"

        # 	cont "CERULEAN CITY"

        # 	done


