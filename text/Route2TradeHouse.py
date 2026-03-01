class Z80_text_Route2TradeHouse:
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
        # LABEL: _Route2TradeHouseScientistText:
        # 	text "A fainted #MON"

        # 	line "can't fight. But, "

        # 	cont "it can still use "

        # 	cont "moves like CUT!"

        # 	done


