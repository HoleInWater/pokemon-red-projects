class Z80_data_wild_maps_Route2:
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
        # LABEL: Route2WildMons
        # 	def_grass_wildmons 25 ; encounter rate

        # 	db  3, RATTATA

        # 	db  3, PIDGEY

        # 	db  4, PIDGEY

        # 	db  4, RATTATA

        # 	db  5, PIDGEY

        # IF DEF(_RED)

        # 	db  3, WEEDLE

        # 	db  2, RATTATA

        # 	db  5, RATTATA

        # 	db  4, WEEDLE

        # 	db  5, WEEDLE

        # ENDC

        # IF DEF(_BLUE)

        # 	db  3, CATERPIE

        # 	db  2, RATTATA

        # 	db  5, RATTATA

        # 	db  4, CATERPIE

        # 	db  5, CATERPIE

        # ENDC

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


