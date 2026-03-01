class Z80_data_maps_objects_AgathasRoom:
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

        # 	const_export AGATHASROOM_AGATHA

        # 

        # LABEL: AgathasRoom_Object
        # 	db $0 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  4, 11, BRUNOS_ROOM, 3

        # 	warp_event  5, 11, BRUNOS_ROOM, 4

        # 	warp_event  4,  0, LANCES_ROOM, 1

        # 	warp_event  5,  0, LANCES_ROOM, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  5,  2, SPRITE_AGATHA, STAY, DOWN, TEXT_AGATHASROOM_AGATHA, OPP_AGATHA, 1

        # 

        # 	def_warps_to AGATHAS_ROOM


