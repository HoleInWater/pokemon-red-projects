class Z80_data_maps_objects_CeruleanCave2F:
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

        # 	const_export CERULEANCAVE2F_PP_UP

        # 	const_export CERULEANCAVE2F_ULTRA_BALL

        # 	const_export CERULEANCAVE2F_FULL_RESTORE

        # 

        # LABEL: CeruleanCave2F_Object
        # 	db $7d ; border block

        # 

        # 	def_warp_events

        # 	warp_event 29,  1, CERULEAN_CAVE_1F, 3

        # 	warp_event 22,  6, CERULEAN_CAVE_1F, 4

        # 	warp_event 19,  7, CERULEAN_CAVE_1F, 5

        # 	warp_event  9,  1, CERULEAN_CAVE_1F, 6

        # 	warp_event  1,  3, CERULEAN_CAVE_1F, 7

        # 	warp_event  3, 11, CERULEAN_CAVE_1F, 8

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event 29,  9, SPRITE_POKE_BALL, STAY, NONE, TEXT_CERULEANCAVE2F_PP_UP, PP_UP

        # 	object_event  4, 15, SPRITE_POKE_BALL, STAY, NONE, TEXT_CERULEANCAVE2F_ULTRA_BALL, ULTRA_BALL

        # 	object_event 13,  6, SPRITE_POKE_BALL, STAY, NONE, TEXT_CERULEANCAVE2F_FULL_RESTORE, FULL_RESTORE

        # 

        # 	def_warps_to CERULEAN_CAVE_2F


