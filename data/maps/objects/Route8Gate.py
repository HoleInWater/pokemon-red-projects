class Z80_data_maps_objects_Route8Gate:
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

        # 	const_export ROUTE8GATE_GUARD

        # 

        # LABEL: Route8Gate_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  0,  3, LAST_MAP, 1

        # 	warp_event  0,  4, LAST_MAP, 2

        # 	warp_event  5,  3, LAST_MAP, 3

        # 	warp_event  5,  4, LAST_MAP, 4

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  2,  1, SPRITE_GUARD, STAY, DOWN, TEXT_ROUTE8GATE_GUARD

        # 

        # 	def_warps_to ROUTE_8_GATE


