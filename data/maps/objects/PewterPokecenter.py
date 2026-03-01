class Z80_data_maps_objects_PewterPokecenter:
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

        # 	const_export PEWTERPOKECENTER_NURSE

        # 	const_export PEWTERPOKECENTER_GENTLEMAN

        # 	const_export PEWTERPOKECENTER_JIGGLYPUFF

        # 	const_export PEWTERPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: PewterPokecenter_Object
        # 	db $0 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LAST_MAP, 7

        # 	warp_event  4,  7, LAST_MAP, 7

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  3,  1, SPRITE_NURSE, STAY, DOWN, TEXT_PEWTERPOKECENTER_NURSE

        # 	object_event 11,  7, SPRITE_GENTLEMAN, STAY, LEFT, TEXT_PEWTERPOKECENTER_GENTLEMAN

        # 	object_event  1,  3, SPRITE_FAIRY, STAY, DOWN, TEXT_PEWTERPOKECENTER_JIGGLYPUFF

        # 	object_event 11,  2, SPRITE_LINK_RECEPTIONIST, STAY, DOWN, TEXT_PEWTERPOKECENTER_LINK_RECEPTIONIST

        # 

        # 	def_warps_to PEWTER_POKECENTER


