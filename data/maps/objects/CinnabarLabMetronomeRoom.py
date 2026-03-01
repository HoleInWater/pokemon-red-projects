class Z80_data_maps_objects_CinnabarLabMetronomeRoom:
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

        # 	const_export CINNABARLABMETRONOMEROOM_SCIENTIST1

        # 	const_export CINNABARLABMETRONOMEROOM_SCIENTIST2

        # 

        # LABEL: CinnabarLabMetronomeRoom_Object
        # 	db $17 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, CINNABAR_LAB, 4

        # 	warp_event  3,  7, CINNABAR_LAB, 4

        # 

        # 	def_bg_events

        # 	bg_event  0,  4, TEXT_CINNABARLABMETRONOMEROOM_PC_KEYBOARD

        # 	bg_event  1,  4, TEXT_CINNABARLABMETRONOMEROOM_PC_MONITOR

        # 	bg_event  2,  1, TEXT_CINNABARLABMETRONOMEROOM_AMBER_PIPE

        # 

        # 	def_object_events

        # 	object_event  7,  2, SPRITE_SCIENTIST, STAY, DOWN, TEXT_CINNABARLABMETRONOMEROOM_SCIENTIST1

        # 	object_event  2,  3, SPRITE_SCIENTIST, WALK, LEFT_RIGHT, TEXT_CINNABARLABMETRONOMEROOM_SCIENTIST2

        # 

        # 	def_warps_to CINNABAR_LAB_METRONOME_ROOM


