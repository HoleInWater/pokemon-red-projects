class Z80_text_SSAnne1F:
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
        # LABEL: _SSAnne1FWaiterText:
        # 	text "Bonjour!"

        # 	line "I am le waiter on"

        # 	cont "this ship!"

        # 

        # 	para "I will be happy"

        # 	line "to serve you any-"

        # 	cont "thing you please!"

        # 

        # 	para "Ah! Le strong"

        # 	line "silent type!"

        # 	done

        # 

        # LABEL: _SSAnne1FSailorText:
        # 	text "The passengers"

        # 	line "are restless!"

        # 

        # 	para "You might be"

        # 	line "challenged by the"

        # 	cont "more bored ones!"

        # 	done


