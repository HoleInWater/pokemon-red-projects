class Z80_data_maps_objects_ViridianForestNorthGate:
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

        # 	const_export VIRIDIANFORESTNORTHGATE_SUPER_NERD

        # 	const_export VIRIDIANFORESTNORTHGATE_GRAMPS

        # 

        # LABEL: ViridianForestNorthGate_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  4,  0, LAST_MAP, 2

        # 	warp_event  5,  0, LAST_MAP, 2

        # 	warp_event  4,  7, VIRIDIAN_FOREST, 1

        # 	warp_event  5,  7, VIRIDIAN_FOREST, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  3,  2, SPRITE_SUPER_NERD, STAY, NONE, TEXT_VIRIDIANFORESTNORTHGATE_SUPER_NERD

        # 	object_event  2,  5, SPRITE_GRAMPS, STAY, NONE, TEXT_VIRIDIANFORESTNORTHGATE_GRAMPS

        # 

        # 	def_warps_to VIRIDIAN_FOREST_NORTH_GATE


