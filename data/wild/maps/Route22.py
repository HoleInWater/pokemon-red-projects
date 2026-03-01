class Z80_data_wild_maps_Route22:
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
        # LABEL: Route22WildMons
        # 	def_grass_wildmons 25 ; encounter rate

        # 	db  3, RATTATA

        # IF DEF(_RED)

        # 	db  3, NIDORAN_M

        # 	db  4, RATTATA

        # 	db  4, NIDORAN_M

        # 	db  2, RATTATA

        # 	db  2, NIDORAN_M

        # 	db  3, SPEAROW

        # 	db  5, SPEAROW

        # 	db  3, NIDORAN_F

        # 	db  4, NIDORAN_F

        # ENDC

        # IF DEF(_BLUE)

        # 	db  3, NIDORAN_F

        # 	db  4, RATTATA

        # 	db  4, NIDORAN_F

        # 	db  2, RATTATA

        # 	db  2, NIDORAN_F

        # 	db  3, SPEAROW

        # 	db  5, SPEAROW

        # 	db  3, NIDORAN_M

        # 	db  4, NIDORAN_M

        # ENDC

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


