class Z80_data_maps_objects_Route16FlyHouse:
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

        # 	const_export ROUTE16FLYHOUSE_BRUNETTE_GIRL

        # 	const_export ROUTE16FLYHOUSE_FEAROW

        # 

        # LABEL: Route16FlyHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 9

        # 	warp_event  3,  7, LAST_MAP, 9

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  2,  3, SPRITE_BRUNETTE_GIRL, STAY, RIGHT, TEXT_ROUTE16FLYHOUSE_BRUNETTE_GIRL

        # 	object_event  6,  4, SPRITE_BIRD, WALK, ANY_DIR, TEXT_ROUTE16FLYHOUSE_FEAROW

        # 

        # 	def_warps_to ROUTE_16_FLY_HOUSE


