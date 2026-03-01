class Z80_data_maps_objects_PewterMart:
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

        # 	const_export PEWTERMART_CLERK

        # 	const_export PEWTERMART_YOUNGSTER

        # 	const_export PEWTERMART_SUPER_NERD

        # 

        # LABEL: PewterMart_Object
        # 	db $0 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LAST_MAP, 5

        # 	warp_event  4,  7, LAST_MAP, 5

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  0,  5, SPRITE_CLERK, STAY, RIGHT, TEXT_PEWTERMART_CLERK

        # 	object_event  3,  3, SPRITE_YOUNGSTER, WALK, UP_DOWN, TEXT_PEWTERMART_YOUNGSTER

        # 	object_event  5,  5, SPRITE_SUPER_NERD, STAY, NONE, TEXT_PEWTERMART_SUPER_NERD

        # 

        # 	def_warps_to PEWTER_MART


