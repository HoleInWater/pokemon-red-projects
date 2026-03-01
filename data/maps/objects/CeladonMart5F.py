class Z80_data_maps_objects_CeladonMart5F:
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

        # 	const_export CELADONMART5F_GENTLEMAN

        # 	const_export CELADONMART5F_SAILOR

        # 	const_export CELADONMART5F_CLERK1

        # 	const_export CELADONMART5F_CLERK2

        # 

        # LABEL: CeladonMart5F_Object
        # 	db $f ; border block

        # 

        # 	def_warp_events

        # 	warp_event 12,  1, CELADON_MART_ROOF, 1

        # 	warp_event 16,  1, CELADON_MART_4F, 2

        # 	warp_event  1,  1, CELADON_MART_ELEVATOR, 1

        # 

        # 	def_bg_events

        # 	bg_event 14,  1, TEXT_CELADONMART5F_CURRENT_FLOOR_SIGN

        # 

        # 	def_object_events

        # 	object_event 14,  5, SPRITE_GENTLEMAN, WALK, UP_DOWN, TEXT_CELADONMART5F_GENTLEMAN

        # 	object_event  2,  6, SPRITE_SAILOR, STAY, NONE, TEXT_CELADONMART5F_SAILOR

        # 	object_event  5,  3, SPRITE_CLERK, STAY, DOWN, TEXT_CELADONMART5F_CLERK1

        # 	object_event  6,  3, SPRITE_CLERK, STAY, DOWN, TEXT_CELADONMART5F_CLERK2

        # 

        # 	def_warps_to CELADON_MART_5F


