class Z80_data_maps_objects_SilphCoElevator:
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
        # LABEL: SilphCoElevator_Object
        # 	db $f ; border block

        # 

        # 	def_warp_events

        # 	warp_event  1,  3, UNUSED_MAP_ED, 1

        # 	warp_event  2,  3, UNUSED_MAP_ED, 1

        # 

        # 	def_bg_events

        # 	bg_event  3,  0, TEXT_SILPHCOELEVATOR_ELEVATOR

        # 

        # 	def_object_events

        # 

        # 	def_warps_to SILPH_CO_ELEVATOR


