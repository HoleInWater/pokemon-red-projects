class Z80_data_wild_maps_SafariZoneWest:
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
        # LABEL: SafariZoneWestWildMons
        # 	def_grass_wildmons 30 ; encounter rate

        # IF DEF(_RED)

        # 	db 25, NIDORAN_M

        # 	db 26, DODUO

        # 	db 23, VENONAT

        # 	db 24, EXEGGCUTE

        # 	db 33, NIDORINO

        # 	db 26, EXEGGCUTE

        # 	db 25, NIDORAN_F

        # ENDC

        # IF DEF(_BLUE)

        # 	db 25, NIDORAN_F

        # 	db 26, DODUO

        # 	db 23, VENONAT

        # 	db 24, EXEGGCUTE

        # 	db 33, NIDORINA

        # 	db 26, EXEGGCUTE

        # 	db 25, NIDORAN_M

        # ENDC

        # 	db 31, VENOMOTH

        # 	db 26, TAUROS

        # 	db 28, KANGASKHAN

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


