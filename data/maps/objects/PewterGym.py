class Z80_data_maps_objects_PewterGym:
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

        # 	const_export PEWTERGYM_BROCK

        # 	const_export PEWTERGYM_COOLTRAINER_M

        # 	const_export PEWTERGYM_GYM_GUIDE

        # 

        # LABEL: PewterGym_Object
        # 	db $3 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  4, 13, LAST_MAP, 3

        # 	warp_event  5, 13, LAST_MAP, 3

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  4,  1, SPRITE_SUPER_NERD, STAY, DOWN, TEXT_PEWTERGYM_BROCK, OPP_BROCK, 1

        # 	object_event  3,  6, SPRITE_COOLTRAINER_M, STAY, RIGHT, TEXT_PEWTERGYM_COOLTRAINER_M, OPP_JR_TRAINER_M, 1

        # 	object_event  7, 10, SPRITE_GYM_GUIDE, STAY, DOWN, TEXT_PEWTERGYM_GYM_GUIDE

        # 

        # 	def_warps_to PEWTER_GYM


