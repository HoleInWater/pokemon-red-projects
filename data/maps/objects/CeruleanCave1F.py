class Z80_data_maps_objects_CeruleanCave1F:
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

        # 	const_export CERULEANCAVE1F_FULL_RESTORE

        # 	const_export CERULEANCAVE1F_MAX_ELIXER

        # 	const_export CERULEANCAVE1F_NUGGET

        # 

        # LABEL: CeruleanCave1F_Object
        # 	db $7d ; border block

        # 

        # 	def_warp_events

        # 	warp_event 24, 17, LAST_MAP, 7

        # 	warp_event 25, 17, LAST_MAP, 7

        # 	warp_event 27,  1, CERULEAN_CAVE_2F, 1

        # 	warp_event 23,  7, CERULEAN_CAVE_2F, 2

        # 	warp_event 18,  9, CERULEAN_CAVE_2F, 3

        # 	warp_event  7,  1, CERULEAN_CAVE_2F, 4

        # 	warp_event  1,  3, CERULEAN_CAVE_2F, 5

        # 	warp_event  3, 11, CERULEAN_CAVE_2F, 6

        # 	warp_event  0,  6, CERULEAN_CAVE_B1F, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  7, 13, SPRITE_POKE_BALL, STAY, NONE, TEXT_CERULEANCAVE1F_FULL_RESTORE, FULL_RESTORE

        # 	object_event 19,  3, SPRITE_POKE_BALL, STAY, NONE, TEXT_CERULEANCAVE1F_MAX_ELIXER, MAX_ELIXER

        # 	object_event  5,  0, SPRITE_POKE_BALL, STAY, NONE, TEXT_CERULEANCAVE1F_NUGGET, NUGGET

        # 

        # 	def_warps_to CERULEAN_CAVE_1F


