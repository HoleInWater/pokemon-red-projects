class Z80_text_VermilionGym:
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
        # LABEL: _VermilionGymLTSurgePreBattleText:
        # 	text "Hey, kid! What do"

        # 	line "you think you're"

        # 	cont "doing here?"

        # 

        # 	para "You won't live"

        # 	line "long in combat!"

        # 	cont "That's for sure!"

        # 

        # 	para "I tell you kid,"

        # 	line "electric #MON"

        # 	cont "saved me during"

        # 	cont "the war!"

        # 

        # 	para "They zapped my"

        # 	line "enemies into"

        # 	cont "paralysis!"

        # 

        # 	para "The same as I'll"

        # 	line "do to you!"

        # 	done


