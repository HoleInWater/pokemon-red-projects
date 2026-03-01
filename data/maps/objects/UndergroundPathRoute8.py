class Z80_data_maps_objects_UndergroundPathRoute8:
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

        # 	const_export UNDERGROUNDPATHROUTE8_GIRL

        # 

        # LABEL: UndergroundPathRoute8_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LAST_MAP, 5

        # 	warp_event  4,  7, LAST_MAP, 5

        # 	warp_event  4,  4, UNDERGROUND_PATH_WEST_EAST, 2

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  3,  4, SPRITE_GIRL, STAY, NONE, TEXT_UNDERGROUNDPATHROUTE8_GIRL

        # 

        # 	def_warps_to UNDERGROUND_PATH_ROUTE_8


