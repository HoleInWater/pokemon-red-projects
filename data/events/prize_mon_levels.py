class Z80_data_events_prize_mon_levels:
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
        # LABEL: PrizeMonLevelDictionary
        # IF DEF(_RED)

        # 	db ABRA,      9

        # 	db CLEFAIRY,  8

        # 	db NIDORINA, 17

        # 

        # 	db DRATINI,  18

        # 	db SCYTHER,  25

        # 	db PORYGON,  26

        # ENDC

        # IF DEF(_BLUE)

        # 	db ABRA,      6

        # 	db CLEFAIRY, 12

        # 	db NIDORINO, 17

        # 

        # 	db PINSIR,   20

        # 	db DRATINI,  24

        # 	db PORYGON,  18

        # ENDC


