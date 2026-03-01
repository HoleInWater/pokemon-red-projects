class Z80_data_maps_objects_UndergroundPathRoute6:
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

        # 	const_export UNDERGROUNDPATHROUTE6_GIRL

        # 

        # LABEL: UndergroundPathRoute6_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LAST_MAP, 4

        # 	warp_event  4,  7, LAST_MAP, 4

        # 	warp_event  4,  4, UNDERGROUND_PATH_NORTH_SOUTH, 2

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  2,  3, SPRITE_GIRL, STAY, NONE, TEXT_UNDERGROUNDPATHROUTE6_GIRL

        # 

        # 	def_warps_to UNDERGROUND_PATH_ROUTE_6


