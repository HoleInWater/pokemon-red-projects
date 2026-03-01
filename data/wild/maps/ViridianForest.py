class Z80_data_wild_maps_ViridianForest:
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
        # LABEL: ViridianForestWildMons
        # 	def_grass_wildmons 8 ; encounter rate

        # IF DEF(_RED)

        # 	db  4, WEEDLE

        # 	db  5, KAKUNA

        # 	db  3, WEEDLE

        # 	db  5, WEEDLE

        # 	db  4, KAKUNA

        # 	db  6, KAKUNA

        # 	db  4, METAPOD

        # 	db  3, CATERPIE

        # ENDC

        # IF DEF(_BLUE)

        # 	db  4, CATERPIE

        # 	db  5, METAPOD

        # 	db  3, CATERPIE

        # 	db  5, CATERPIE

        # 	db  4, METAPOD

        # 	db  6, METAPOD

        # 	db  4, KAKUNA

        # 	db  3, WEEDLE

        # ENDC

        # 	db  3, PIKACHU

        # 	db  5, PIKACHU

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


