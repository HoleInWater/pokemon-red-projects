class Z80_data_maps_objects_Route1:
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

        # 	const_export ROUTE1_YOUNGSTER1

        # 	const_export ROUTE1_YOUNGSTER2

        # 

        # LABEL: Route1_Object
        # 	db $b ; border block

        # 

        # 	def_warp_events

        # 

        # 	def_bg_events

        # 	bg_event  9, 27, TEXT_ROUTE1_SIGN

        # 

        # 	def_object_events

        # 	object_event  5, 24, SPRITE_YOUNGSTER, WALK, UP_DOWN, TEXT_ROUTE1_YOUNGSTER1

        # 	object_event 15, 13, SPRITE_YOUNGSTER, WALK, LEFT_RIGHT, TEXT_ROUTE1_YOUNGSTER2

        # 

        # 	def_warps_to ROUTE_1

        # 

        # 	; unused

        # 	warp_to 2, 7, 4


