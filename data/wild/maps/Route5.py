class Z80_data_wild_maps_Route5:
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
        # LABEL: Route5WildMons
        # 	def_grass_wildmons 15 ; encounter rate

        # IF DEF(_RED)

        # 	db 13, ODDISH

        # 	db 13, PIDGEY

        # 	db 15, PIDGEY

        # 	db 10, MANKEY

        # 	db 12, MANKEY

        # 	db 15, ODDISH

        # 	db 16, ODDISH

        # 	db 16, PIDGEY

        # 	db 14, MANKEY

        # 	db 16, MANKEY

        # ENDC

        # IF DEF(_BLUE)

        # 	db 13, BELLSPROUT

        # 	db 13, PIDGEY

        # 	db 15, PIDGEY

        # 	db 10, MEOWTH

        # 	db 12, MEOWTH

        # 	db 15, BELLSPROUT

        # 	db 16, BELLSPROUT

        # 	db 16, PIDGEY

        # 	db 14, MEOWTH

        # 	db 16, MEOWTH

        # ENDC

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


