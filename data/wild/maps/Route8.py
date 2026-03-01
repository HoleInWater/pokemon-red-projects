class Z80_data_wild_maps_Route8:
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
        # LABEL: Route8WildMons
        # 	def_grass_wildmons 15 ; encounter rate

        # 	db 18, PIDGEY

        # IF DEF(_RED)

        # 	db 18, MANKEY

        # 	db 17, EKANS

        # 	db 16, GROWLITHE

        # 	db 20, PIDGEY

        # 	db 20, MANKEY

        # 	db 19, EKANS

        # 	db 17, GROWLITHE

        # 	db 15, GROWLITHE

        # 	db 18, GROWLITHE

        # ENDC

        # IF DEF(_BLUE)

        # 	db 18, MEOWTH

        # 	db 17, SANDSHREW

        # 	db 16, VULPIX

        # 	db 20, PIDGEY

        # 	db 20, MEOWTH

        # 	db 19, SANDSHREW

        # 	db 17, VULPIX

        # 	db 15, VULPIX

        # 	db 18, VULPIX

        # ENDC

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


