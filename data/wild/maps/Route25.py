class Z80_data_wild_maps_Route25:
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
        # LABEL: Route25WildMons
        # 	def_grass_wildmons 15 ; encounter rate

        # IF DEF(_RED)

        # 	db  8, WEEDLE

        # 	db  9, KAKUNA

        # 	db 13, PIDGEY

        # 	db 12, ODDISH

        # 	db 13, ODDISH

        # 	db 12, ABRA

        # 	db 14, ODDISH

        # 	db 10, ABRA

        # 	db  7, METAPOD

        # 	db  8, CATERPIE

        # ENDC

        # IF DEF(_BLUE)

        # 	db  8, CATERPIE

        # 	db  9, METAPOD

        # 	db 13, PIDGEY

        # 	db 12, BELLSPROUT

        # 	db 13, BELLSPROUT

        # 	db 12, ABRA

        # 	db 14, BELLSPROUT

        # 	db 10, ABRA

        # 	db  7, KAKUNA

        # 	db  8, WEEDLE

        # ENDC

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


