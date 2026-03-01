class Z80_data_maps_objects_RockTunnelPokecenter:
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

        # 	const_export ROCKTUNNELPOKECENTER_NURSE

        # 	const_export ROCKTUNNELPOKECENTER_GENTLEMAN

        # 	const_export ROCKTUNNELPOKECENTER_FISHER

        # 	const_export ROCKTUNNELPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: RockTunnelPokecenter_Object
        # 	db $0 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LAST_MAP, 1

        # 	warp_event  4,  7, LAST_MAP, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  3,  1, SPRITE_NURSE, STAY, DOWN, TEXT_ROCKTUNNELPOKECENTER_NURSE

        # 	object_event  7,  3, SPRITE_GENTLEMAN, WALK, LEFT_RIGHT, TEXT_ROCKTUNNELPOKECENTER_GENTLEMAN

        # 	object_event  2,  5, SPRITE_FISHER, STAY, NONE, TEXT_ROCKTUNNELPOKECENTER_FISHER

        # 	object_event 11,  2, SPRITE_LINK_RECEPTIONIST, STAY, DOWN, TEXT_ROCKTUNNELPOKECENTER_LINK_RECEPTIONIST

        # 

        # 	def_warps_to ROCK_TUNNEL_POKECENTER


