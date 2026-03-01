class Z80_data_wild_maps_Route9:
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
        # LABEL: Route9WildMons
        # 	def_grass_wildmons 15 ; encounter rate

        # 	db 16, RATTATA

        # 	db 16, SPEAROW

        # 	db 14, RATTATA

        # IF DEF(_RED)

        # 	db 11, EKANS

        # 	db 13, SPEAROW

        # 	db 15, EKANS

        # 	db 17, RATTATA

        # 	db 17, SPEAROW

        # 	db 13, EKANS

        # 	db 17, EKANS

        # ENDC

        # IF DEF(_BLUE)

        # 	db 11, SANDSHREW

        # 	db 13, SPEAROW

        # 	db 15, SANDSHREW

        # 	db 17, RATTATA

        # 	db 17, SPEAROW

        # 	db 13, SANDSHREW

        # 	db 17, SANDSHREW

        # ENDC

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


