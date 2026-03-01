class Z80_data_maps_objects_ChampionsRoom:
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

        # 	const_export CHAMPIONSROOM_RIVAL

        # 	const_export CHAMPIONSROOM_OAK

        # 

        # LABEL: ChampionsRoom_Object
        # 	db $3 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LANCES_ROOM, 2

        # 	warp_event  4,  7, LANCES_ROOM, 3

        # 	warp_event  3,  0, HALL_OF_FAME, 1

        # 	warp_event  4,  0, HALL_OF_FAME, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  4,  2, SPRITE_BLUE, STAY, DOWN, TEXT_CHAMPIONSROOM_RIVAL

        # 	object_event  3,  7, SPRITE_OAK, STAY, UP, TEXT_CHAMPIONSROOM_OAK

        # 

        # 	def_warps_to CHAMPIONS_ROOM


