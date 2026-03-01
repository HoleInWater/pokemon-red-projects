class Z80_data_maps_objects_Route7:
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
        # LABEL: Route7_Object
        # 	db $f ; border block

        # 

        # 	def_warp_events

        # 	warp_event 18,  9, ROUTE_7_GATE, 3

        # 	warp_event 18, 10, ROUTE_7_GATE, 4

        # 	warp_event 11,  9, ROUTE_7_GATE, 1

        # 	warp_event 11, 10, ROUTE_7_GATE, 2

        # 	warp_event  5, 13, UNDERGROUND_PATH_ROUTE_7, 1

        # 

        # 	def_bg_events

        # 	bg_event  3, 13, TEXT_ROUTE7_UNDERGROUND_PATH_SIGN

        # 

        # 	def_object_events

        # 

        # 	def_warps_to ROUTE_7


