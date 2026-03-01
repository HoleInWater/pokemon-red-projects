class Z80_data_maps_objects_ViridianSchoolHouse:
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

        # 	const_export VIRIDIANSCHOOLHOUSE_BRUNETTE_GIRL

        # 	const_export VIRIDIANSCHOOLHOUSE_COOLTRAINER_F

        # 

        # LABEL: ViridianSchoolHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 3

        # 	warp_event  3,  7, LAST_MAP, 3

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  3,  5, SPRITE_BRUNETTE_GIRL, STAY, UP, TEXT_VIRIDIANSCHOOLHOUSE_BRUNETTE_GIRL

        # 	object_event  4,  1, SPRITE_COOLTRAINER_F, STAY, DOWN, TEXT_VIRIDIANSCHOOLHOUSE_COOLTRAINER_F

        # 

        # 	def_warps_to VIRIDIAN_SCHOOL_HOUSE


