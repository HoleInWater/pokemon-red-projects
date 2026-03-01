class Z80_data_wild_maps_Route7:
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
        # LABEL: Route7WildMons
        # 	def_grass_wildmons 15 ; encounter rate

        # 	db 19, PIDGEY

        # IF DEF(_RED)

        # 	db 19, ODDISH

        # 	db 17, MANKEY

        # 	db 22, ODDISH

        # 	db 22, PIDGEY

        # 	db 18, MANKEY

        # 	db 18, GROWLITHE

        # 	db 20, GROWLITHE

        # 	db 19, MANKEY

        # 	db 20, MANKEY

        # ENDC

        # IF DEF(_BLUE)

        # 	db 19, BELLSPROUT

        # 	db 17, MEOWTH

        # 	db 22, BELLSPROUT

        # 	db 22, PIDGEY

        # 	db 18, MEOWTH

        # 	db 18, VULPIX

        # 	db 20, VULPIX

        # 	db 19, MEOWTH

        # 	db 20, MEOWTH

        # ENDC

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


