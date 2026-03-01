class Z80_data_maps_objects_Route5:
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
        # LABEL: Route5_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event 10, 29, ROUTE_5_GATE, 4

        # 	warp_event  9, 29, ROUTE_5_GATE, 3

        # 	warp_event 10, 33, ROUTE_5_GATE, 1

        # 	warp_event 17, 27, UNDERGROUND_PATH_ROUTE_5, 1

        # 	warp_event 10, 21, DAYCARE, 1

        # 

        # 	def_bg_events

        # 	bg_event 17, 29, TEXT_ROUTE5_UNDERGROUND_PATH_SIGN

        # 

        # 	def_object_events

        # 

        # 	def_warps_to ROUTE_5


