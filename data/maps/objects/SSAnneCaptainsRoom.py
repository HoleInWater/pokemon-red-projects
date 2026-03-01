class Z80_data_maps_objects_SSAnneCaptainsRoom:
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

        # 	const_export SSANNECAPTAINSROOM_CAPTAIN

        # 

        # LABEL: SSAnneCaptainsRoom_Object
        # 	db $c ; border block

        # 

        # 	def_warp_events

        # 	warp_event  0,  7, SS_ANNE_2F, 9

        # 

        # 	def_bg_events

        # 	bg_event  4,  1, TEXT_SSANNECAPTAINSROOM_TRASH

        # 	bg_event  1,  2, TEXT_SSANNECAPTAINSROOM_SEASICK_BOOK

        # 

        # 	def_object_events

        # 	object_event  4,  2, SPRITE_CAPTAIN, STAY, UP, TEXT_SSANNECAPTAINSROOM_CAPTAIN

        # 

        # 	def_warps_to SS_ANNE_CAPTAINS_ROOM


