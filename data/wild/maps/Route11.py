class Z80_data_wild_maps_Route11:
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
        # LABEL: Route11WildMons
        # 	def_grass_wildmons 15 ; encounter rate

        # IF DEF(_RED)

        # 	db 14, EKANS

        # 	db 15, SPEAROW

        # 	db 12, EKANS

        # 	db  9, DROWZEE

        # 	db 13, SPEAROW

        # 	db 13, DROWZEE

        # 	db 15, EKANS

        # ENDC

        # IF DEF(_BLUE)

        # 	db 14, SANDSHREW

        # 	db 15, SPEAROW

        # 	db 12, SANDSHREW

        # 	db  9, DROWZEE

        # 	db 13, SPEAROW

        # 	db 13, DROWZEE

        # 	db 15, SANDSHREW

        # ENDC

        # 	db 17, SPEAROW

        # 	db 11, DROWZEE

        # 	db 15, DROWZEE

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


