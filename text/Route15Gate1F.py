class Z80_text_Route15Gate1F:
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
        # LABEL: _Route15Gate1FGuardText:
        # 	text "Are you working"

        # 	line "on a #DEX?"

        # 

        # 	para "PROF.OAK's AIDE"

        # 	line "came by here."

        # 	done


