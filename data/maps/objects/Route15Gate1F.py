class Z80_data_maps_objects_Route15Gate1F:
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

        # 	const_export ROUTE15GATE1F_GUARD

        # 

        # LABEL: Route15Gate1F_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  0,  4, LAST_MAP, 1

        # 	warp_event  0,  5, LAST_MAP, 2

        # 	warp_event  7,  4, LAST_MAP, 3

        # 	warp_event  7,  5, LAST_MAP, 4

        # 	warp_event  6,  8, ROUTE_15_GATE_2F, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  4,  1, SPRITE_GUARD, STAY, NONE, TEXT_ROUTE15GATE1F_GUARD

        # 

        # 	def_warps_to ROUTE_15_GATE_1F


