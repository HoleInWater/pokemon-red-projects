class Z80_text_PewterMart:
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
        # LABEL: _PewterMartYoungsterText:
        # 	text "A shady, old man"

        # 	line "got me to buy"

        # 	cont "this really weird"

        # 	cont "fish #MON!"

        # 

        # 	para "It's totally weak"

        # 	line "and it cost ¥500!"

        # 	done

        # 

        # LABEL: _PewterMartSuperNerdText:
        # 	text "Good things can"

        # 	line "happen if you"

        # 	cont "raise #MON"

        # 	cont "diligently, even"

        # 	cont "the weak ones!"

        # 	done


