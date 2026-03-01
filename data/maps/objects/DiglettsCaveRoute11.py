class Z80_data_maps_objects_DiglettsCaveRoute11:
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
        # 	object_const_def

        # 	const_export DIGLETTSCAVEROUTE11_GAMBLER

        # 

        # LABEL: DiglettsCaveRoute11_Object
        # 	db $7d ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 5

        # 	warp_event  3,  7, LAST_MAP, 5

        # 	warp_event  4,  4, DIGLETTS_CAVE, 2

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  2,  3, SPRITE_GAMBLER, STAY, NONE, TEXT_DIGLETTSCAVEROUTE11_GAMBLER

        # 

        # 	def_warps_to DIGLETTS_CAVE_ROUTE_11


