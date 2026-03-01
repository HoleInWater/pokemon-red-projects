class Z80_data_maps_objects_HallOfFame:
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

        # 	const_export HALLOFFAME_OAK

        # 

        # LABEL: HallOfFame_Object
        # 	db $3 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  4,  7, CHAMPIONS_ROOM, 3

        # 	warp_event  5,  7, CHAMPIONS_ROOM, 4

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  5,  2, SPRITE_OAK, STAY, DOWN, TEXT_HALLOFFAME_OAK

        # 

        # 	def_warps_to HALL_OF_FAME


