class Z80_data_wild_maps_SafariZoneCenter:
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
        # LABEL: SafariZoneCenterWildMons
        # 	def_grass_wildmons 30 ; encounter rate

        # IF DEF(_RED)

        # 	db 22, NIDORAN_M

        # 	db 25, RHYHORN

        # 	db 22, VENONAT

        # 	db 24, EXEGGCUTE

        # 	db 31, NIDORINO

        # 	db 25, EXEGGCUTE

        # 	db 31, NIDORINA

        # 	db 30, PARASECT

        # 	db 23, SCYTHER

        # ENDC

        # IF DEF(_BLUE)

        # 	db 22, NIDORAN_F

        # 	db 25, RHYHORN

        # 	db 22, VENONAT

        # 	db 24, EXEGGCUTE

        # 	db 31, NIDORINA

        # 	db 25, EXEGGCUTE

        # 	db 31, NIDORINO

        # 	db 30, PARASECT

        # 	db 23, PINSIR

        # ENDC

        # 	db 23, CHANSEY

        # 	end_grass_wildmons

        # 

        # 	def_water_wildmons 0 ; encounter rate

        # 	end_water_wildmons


