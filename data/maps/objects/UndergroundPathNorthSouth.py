class Z80_data_maps_objects_UndergroundPathNorthSouth:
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
        # LABEL: UndergroundPathNorthSouth_Object
        # 	db $1 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  5,  4, UNDERGROUND_PATH_ROUTE_5, 3

        # 	warp_event  2, 41, UNDERGROUND_PATH_ROUTE_6, 3

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 

        # 	def_warps_to UNDERGROUND_PATH_NORTH_SOUTH


