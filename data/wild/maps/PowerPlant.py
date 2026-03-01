class Z80_data_wild_maps_PowerPlant:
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
        # LABEL: PowerPlantWildMons
        # 	def_grass_wildmons 10 ; encounter rate

        # 	db 21, VOLTORB

        # 	db 21, MAGNEMITE

        # 	db 20, PIKACHU

        # 	db 24, PIKACHU

        # 	db 23, MAGNEMITE

        # 	db 23, VOLTORB

        # 	db 32, MAGNETON

        # 	db 35, MAGNETON

        # IF DEF(_RED)

        # 	db 33, ELECTABUZZ

        # 	db 36, ELECTABUZZ

        # ENDC

        # IF DEF(_BLUE)

        # 	db 33, RAICHU

        # 	db 36, RAICHU

        # ENDC

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


