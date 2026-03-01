class Z80_data_maps_objects_ViridianForestSouthGate:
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

        # 	const_export VIRIDIANFORESTSOUTHGATE_GIRL

        # 	const_export VIRIDIANFORESTSOUTHGATE_LITTLE_GIRL

        # 

        # LABEL: ViridianForestSouthGate_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  4,  0, VIRIDIAN_FOREST, 4

        # 	warp_event  5,  0, VIRIDIAN_FOREST, 5

        # 	warp_event  4,  7, LAST_MAP, 6

        # 	warp_event  5,  7, LAST_MAP, 6

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  8,  4, SPRITE_GIRL, STAY, LEFT, TEXT_VIRIDIANFORESTSOUTHGATE_GIRL

        # 	object_event  2,  4, SPRITE_LITTLE_GIRL, WALK, UP_DOWN, TEXT_VIRIDIANFORESTSOUTHGATE_LITTLE_GIRL

        # 

        # 	def_warps_to VIRIDIAN_FOREST_SOUTH_GATE


