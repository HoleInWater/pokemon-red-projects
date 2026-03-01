class Z80_data_maps_objects_CeruleanTrashedHouse:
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

        # 	const_export CERULEANTRASHEDHOUSE_FISHING_GURU

        # 	const_export CERULEANTRASHEDHOUSE_GIRL

        # 

        # LABEL: CeruleanTrashedHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 1

        # 	warp_event  3,  7, LAST_MAP, 1

        # 	warp_event  3,  0, LAST_MAP, 8

        # 

        # 	def_bg_events

        # 	bg_event  3,  0, TEXT_CERULEANTRASHEDHOUSE_WALL_HOLE

        # 

        # 	def_object_events

        # 	object_event  2,  1, SPRITE_FISHING_GURU, STAY, DOWN, TEXT_CERULEANTRASHEDHOUSE_FISHING_GURU

        # 	object_event  5,  6, SPRITE_GIRL, WALK, LEFT_RIGHT, TEXT_CERULEANTRASHEDHOUSE_GIRL

        # 

        # 	def_warps_to CERULEAN_TRASHED_HOUSE


