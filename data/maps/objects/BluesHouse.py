class Z80_data_maps_objects_BluesHouse:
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

        # 	const_export BLUESHOUSE_DAISY1

        # 	const_export BLUESHOUSE_DAISY2

        # 	const_export BLUESHOUSE_TOWN_MAP

        # 

        # LABEL: BluesHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 2

        # 	warp_event  3,  7, LAST_MAP, 2

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  2,  3, SPRITE_DAISY, STAY, RIGHT, TEXT_BLUESHOUSE_DAISY_SITTING

        # 	object_event  6,  4, SPRITE_DAISY, WALK, UP_DOWN, TEXT_BLUESHOUSE_DAISY_WALKING, 0

        # 	object_event  3,  3, SPRITE_POKEDEX, STAY, NONE, TEXT_BLUESHOUSE_TOWN_MAP, 0

        # 

        # 	def_warps_to BLUES_HOUSE


