class Z80_data_player_names:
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
        # IF DEF(_RED)

        # LABEL: DefaultNamesPlayer
        # 	db   "NEW NAME"

        # 	next "RED"

        # 	next "ASH"

        # 	next "JACK"

        # 	db   "@"

        # 

        # LABEL: DefaultNamesRival
        # 	db   "NEW NAME"

        # 	next "BLUE"

        # 	next "GARY"

        # 	next "JOHN"

        # 	db   "@"

        # ENDC

        # 

        # IF DEF(_BLUE)

        # LABEL: DefaultNamesPlayer
        # 	db   "NEW NAME"

        # 	next "BLUE"

        # 	next "GARY"

        # 	next "JOHN"

        # 	db   "@"

        # 

        # LABEL: DefaultNamesRival
        # 	db   "NEW NAME"

        # 	next "RED"

        # 	next "ASH"

        # 	next "JACK"

        # 	db   "@"

        # ENDC


