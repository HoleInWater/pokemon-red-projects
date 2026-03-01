class Z80_data_maps_objects_CinnabarLab:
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

        # 	const_export CINNABARLAB_FISHING_GURU

        # 

        # LABEL: CinnabarLab_Object
        # 	db $17 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 3

        # 	warp_event  3,  7, LAST_MAP, 3

        # 	warp_event  8,  4, CINNABAR_LAB_TRADE_ROOM, 1

        # 	warp_event 12,  4, CINNABAR_LAB_METRONOME_ROOM, 1

        # 	warp_event 16,  4, CINNABAR_LAB_FOSSIL_ROOM, 1

        # 

        # 	def_bg_events

        # 	bg_event  3,  2, TEXT_CINNABARLAB_PHOTO

        # 	bg_event  9,  4, TEXT_CINNABARLAB_MEETING_ROOM_SIGN

        # 	bg_event 13,  4, TEXT_CINNABARLAB_R_AND_D_SIGN

        # 	bg_event 17,  4, TEXT_CINNABARLAB_TESTING_ROOM_SIGN

        # 

        # 	def_object_events

        # 	object_event  1,  3, SPRITE_FISHING_GURU, STAY, NONE, TEXT_CINNABARLAB_FISHING_GURU

        # 

        # 	def_warps_to CINNABAR_LAB


