class Z80_data_maps_objects_BikeShop:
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

        # 	const_export BIKESHOP_CLERK

        # 	const_export BIKESHOP_MIDDLE_AGED_WOMAN

        # 	const_export BIKESHOP_YOUNGSTER

        # 

        # LABEL: BikeShop_Object
        # 	db $e ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 5

        # 	warp_event  3,  7, LAST_MAP, 5

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  6,  2, SPRITE_BIKE_SHOP_CLERK, STAY, NONE, TEXT_BIKESHOP_CLERK

        # 	object_event  5,  6, SPRITE_MIDDLE_AGED_WOMAN, WALK, UP_DOWN, TEXT_BIKESHOP_MIDDLE_AGED_WOMAN

        # 	object_event  1,  3, SPRITE_YOUNGSTER, STAY, UP, TEXT_BIKESHOP_YOUNGSTER

        # 

        # 	def_warps_to BIKE_SHOP


