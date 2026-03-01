class Z80_data_maps_objects_CeladonChiefHouse:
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

        # 	const_export CELADONCHIEFHOUSE_CHIEF

        # 	const_export CELADONCHIEFHOUSE_ROCKET

        # 	const_export CELADONCHIEFHOUSE_SAILOR

        # 

        # LABEL: CeladonChiefHouse_Object
        # 	db $f ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 12

        # 	warp_event  3,  7, LAST_MAP, 12

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  4,  2, SPRITE_GRAMPS, STAY, DOWN, TEXT_CELADONCHIEFHOUSE_CHIEF

        # 	object_event  1,  4, SPRITE_ROCKET, WALK, ANY_DIR, TEXT_CELADONCHIEFHOUSE_ROCKET

        # 	object_event  5,  6, SPRITE_SAILOR, STAY, LEFT, TEXT_CELADONCHIEFHOUSE_SAILOR

        # 

        # 	def_warps_to CELADON_CHIEF_HOUSE


