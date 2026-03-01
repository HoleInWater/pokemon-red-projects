class Z80_data_maps_objects_SaffronPokecenter:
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

        # 	const_export SAFFRONPOKECENTER_NURSE

        # 	const_export SAFFRONPOKECENTER_BEAUTY

        # 	const_export SAFFRONPOKECENTER_GENTLEMAN

        # 	const_export SAFFRONPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: SaffronPokecenter_Object
        # 	db $0 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LAST_MAP, 7

        # 	warp_event  4,  7, LAST_MAP, 7

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  3,  1, SPRITE_NURSE, STAY, DOWN, TEXT_SAFFRONPOKECENTER_NURSE

        # 	object_event  5,  5, SPRITE_BEAUTY, STAY, NONE, TEXT_SAFFRONPOKECENTER_BEAUTY

        # 	object_event  8,  3, SPRITE_GENTLEMAN, STAY, DOWN, TEXT_SAFFRONPOKECENTER_GENTLEMAN

        # 	object_event 11,  2, SPRITE_LINK_RECEPTIONIST, STAY, DOWN, TEXT_SAFFRONPOKECENTER_LINK_RECEPTIONIST

        # 

        # 	def_warps_to SAFFRON_POKECENTER


