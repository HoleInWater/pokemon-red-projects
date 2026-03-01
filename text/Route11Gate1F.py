class Z80_text_Route11Gate1F:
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
        # LABEL: _Route11Gate1FGuardText:
        # 	text "When you catch"

        # 	line "lots of #MON,"

        # 	cont "isn't it hard to"

        # 	cont "think up names?"

        # 

        # 	para "In LAVENDER TOWN,"

        # 	line "there's a man who"

        # 	cont "rates #MON"

        # 	cont "nicknames."

        # 

        # 	para "He'll help you"

        # 	line "rename them too!"

        # 	done


