class Z80_data_wild_maps_Route23:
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
        # LABEL: Route23WildMons
        # 	def_grass_wildmons 10 ; encounter rate

        # IF DEF(_RED)

        # 	db 26, EKANS

        # ENDC

        # IF DEF(_BLUE)

        # 	db 26, SANDSHREW

        # ENDC

        # 	db 33, DITTO

        # 	db 26, SPEAROW

        # 	db 38, FEAROW

        # 	db 38, DITTO

        # 	db 38, FEAROW

        # IF DEF(_RED)

        # 	db 41, ARBOK

        # ENDC

        # IF DEF(_BLUE)

        # 	db 41, SANDSLASH

        # ENDC

        # 	db 43, DITTO

        # 	db 41, FEAROW

        # 	db 43, FEAROW

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


