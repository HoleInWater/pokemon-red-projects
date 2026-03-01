class Z80_data_maps_objects_Route12Gate1F:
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

        # 	const_export ROUTE12GATE1F_GUARD

        # 

        # LABEL: Route12Gate1F_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  4,  0, LAST_MAP, 1

        # 	warp_event  5,  0, LAST_MAP, 2

        # 	warp_event  4,  7, LAST_MAP, 3

        # 	warp_event  5,  7, LAST_MAP, 3

        # 	warp_event  8,  6, ROUTE_12_GATE_2F, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  1,  3, SPRITE_GUARD, STAY, NONE, TEXT_ROUTE12GATE1F_GUARD

        # 

        # 	def_warps_to ROUTE_12_GATE_1F


