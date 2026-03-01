class Z80_data_maps_objects_SilphCo1F:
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

        # 	const_export SILPHCO1F_LINK_RECEPTIONIST

        # 

        # LABEL: SilphCo1F_Object
        # 	db $2e ; border block

        # 

        # 	def_warp_events

        # 	warp_event 10, 17, LAST_MAP, 6

        # 	warp_event 11, 17, LAST_MAP, 6

        # 	warp_event 26,  0, SILPH_CO_2F, 1

        # 	warp_event 20,  0, SILPH_CO_ELEVATOR, 1

        # 	warp_event 16, 10, SILPH_CO_3F, 7

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  4,  2, SPRITE_LINK_RECEPTIONIST, STAY, DOWN, TEXT_SILPHCO1F_LINK_RECEPTIONIST

        # 

        # 	def_warps_to SILPH_CO_1F


