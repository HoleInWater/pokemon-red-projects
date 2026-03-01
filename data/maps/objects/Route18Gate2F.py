class Z80_data_maps_objects_Route18Gate2F:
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

        # 	const_export ROUTE18GATE2F_YOUNGSTER

        # 

        # LABEL: Route18Gate2F_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  7,  7, ROUTE_18_GATE_1F, 5

        # 

        # 	def_bg_events

        # 	bg_event  1,  2, TEXT_ROUTE18GATE2F_LEFT_BINOCULARS

        # 	bg_event  6,  2, TEXT_ROUTE18GATE2F_RIGHT_BINOCULARS

        # 

        # 	def_object_events

        # 	object_event  4,  2, SPRITE_YOUNGSTER, WALK, LEFT_RIGHT, TEXT_ROUTE18GATE2F_YOUNGSTER

        # 

        # 	def_warps_to ROUTE_18_GATE_2F


