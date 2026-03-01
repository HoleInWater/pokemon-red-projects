class Z80_data_player_names_list:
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

        # LABEL: DefaultNamesPlayerList
        # 	db "NEW NAME@"

        # 	db "RED@"

        # 	db "ASH@"

        # 	db "JACK@"

        # 

        # LABEL: DefaultNamesRivalList
        # 	db "NEW NAME@"

        # 	db "BLUE@"

        # 	db "GARY@"

        # 	db "JOHN@"

        # ENDC

        # 

        # IF DEF(_BLUE)

        # LABEL: DefaultNamesPlayerList
        # 	db "NEW NAME@"

        # 	db "BLUE@"

        # 	db "GARY@"

        # 	db "JOHN@"

        # 

        # LABEL: DefaultNamesRivalList
        # 	db "NEW NAME@"

        # 	db "RED@"

        # 	db "ASH@"

        # 	db "JACK@"

        # ENDC


