class Z80_data_maps_objects_VermilionMart:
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

        # 	const_export VERMILIONMART_CLERK

        # 	const_export VERMILIONMART_COOLTRAINER_M

        # 	const_export VERMILIONMART_COOLTRAINER_F

        # 

        # LABEL: VermilionMart_Object
        # 	db $0 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LAST_MAP, 3

        # 	warp_event  4,  7, LAST_MAP, 3

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  0,  5, SPRITE_CLERK, STAY, RIGHT, TEXT_VERMILIONMART_CLERK

        # 	object_event  5,  6, SPRITE_COOLTRAINER_M, STAY, NONE, TEXT_VERMILIONMART_COOLTRAINER_M

        # 	object_event  3,  3, SPRITE_COOLTRAINER_F, WALK, LEFT_RIGHT, TEXT_VERMILIONMART_COOLTRAINER_F

        # 

        # 	def_warps_to VERMILION_MART


