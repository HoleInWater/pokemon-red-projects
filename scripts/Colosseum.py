class Z80_scripts_Colosseum:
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
        # LABEL: Colosseum_Script
        # Jump to TradeCenter_Script
        # 

        # LABEL: Colosseum_TextPointers
        # 	def_text_pointers

        # 	dw_const ColosseumOpponentText, TEXT_COLOSSEUM_OPPONENT

        # 

        # LABEL: ColosseumOpponentText
        # 	text_far _ColosseumOpponentText

        # 	text_end


