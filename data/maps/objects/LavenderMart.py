class Z80_data_maps_objects_LavenderMart:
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

        # 	const_export LAVENDERMART_CLERK

        # 	const_export LAVENDERMART_BALDING_GUY

        # 	const_export LAVENDERMART_COOLTRAINER_M

        # 

        # LABEL: LavenderMart_Object
        # 	db $0 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LAST_MAP, 4

        # 	warp_event  4,  7, LAST_MAP, 4

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  0,  5, SPRITE_CLERK, STAY, RIGHT, TEXT_LAVENDERMART_CLERK

        # 	object_event  3,  4, SPRITE_BALDING_GUY, STAY, NONE, TEXT_LAVENDERMART_BALDING_GUY

        # 	object_event  7,  2, SPRITE_COOLTRAINER_M, STAY, NONE, TEXT_LAVENDERMART_COOLTRAINER_M

        # 

        # 	def_warps_to LAVENDER_MART


