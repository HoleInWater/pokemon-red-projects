class Z80_data_maps_objects_CopycatsHouse2F:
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

        # 	const_export COPYCATSHOUSE2F_COPYCAT

        # 	const_export COPYCATSHOUSE2F_DODUO

        # 	const_export COPYCATSHOUSE2F_MONSTER

        # 	const_export COPYCATSHOUSE2F_BIRD

        # 	const_export COPYCATSHOUSE2F_FAIRY

        # 

        # LABEL: CopycatsHouse2F_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  7,  1, COPYCATS_HOUSE_1F, 3

        # 

        # 	def_bg_events

        # 	bg_event  3,  5, TEXT_COPYCATSHOUSE2F_SNES

        # 	bg_event  0,  1, TEXT_COPYCATSHOUSE2F_PC

        # 

        # 	def_object_events

        # 	object_event  4,  3, SPRITE_BRUNETTE_GIRL, WALK, ANY_DIR, TEXT_COPYCATSHOUSE2F_COPYCAT

        # 	object_event  4,  6, SPRITE_BIRD, WALK, LEFT_RIGHT, TEXT_COPYCATSHOUSE2F_DODUO

        # 	object_event  5,  1, SPRITE_MONSTER, STAY, DOWN, TEXT_COPYCATSHOUSE2F_MONSTER

        # 	object_event  2,  0, SPRITE_BIRD, STAY, DOWN, TEXT_COPYCATSHOUSE2F_BIRD

        # 	object_event  1,  6, SPRITE_FAIRY, STAY, RIGHT, TEXT_COPYCATSHOUSE2F_FAIRY

        # 

        # 	def_warps_to COPYCATS_HOUSE_2F


