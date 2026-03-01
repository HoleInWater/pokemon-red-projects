class Z80_data_maps_objects_Route5Gate:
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

        # 	const_export ROUTE5GATE_GUARD

        # 

        # LABEL: Route5Gate_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  5, LAST_MAP, 3

        # 	warp_event  4,  5, LAST_MAP, 3

        # 	warp_event  3,  0, LAST_MAP, 2

        # 	warp_event  4,  0, LAST_MAP, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  1,  3, SPRITE_GUARD, STAY, RIGHT, TEXT_ROUTE5GATE_GUARD

        # 

        # 	def_warps_to ROUTE_5_GATE


