class Z80_data_maps_objects_CinnabarPokecenter:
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

        # 	const_export CINNABARPOKECENTER_NURSE

        # 	const_export CINNABARPOKECENTER_COOLTRAINER_F

        # 	const_export CINNABARPOKECENTER_GENTLEMAN

        # 	const_export CINNABARPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: CinnabarPokecenter_Object
        # 	db $0 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LAST_MAP, 4

        # 	warp_event  4,  7, LAST_MAP, 4

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  3,  1, SPRITE_NURSE, STAY, DOWN, TEXT_CINNABARPOKECENTER_NURSE

        # 	object_event  9,  4, SPRITE_COOLTRAINER_F, WALK, ANY_DIR, TEXT_CINNABARPOKECENTER_COOLTRAINER_F

        # 	object_event  2,  6, SPRITE_GENTLEMAN, STAY, NONE, TEXT_CINNABARPOKECENTER_GENTLEMAN

        # 	object_event 11,  2, SPRITE_LINK_RECEPTIONIST, STAY, DOWN, TEXT_CINNABARPOKECENTER_LINK_RECEPTIONIST

        # 

        # 	def_warps_to CINNABAR_POKECENTER


