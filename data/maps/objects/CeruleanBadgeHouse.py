class Z80_data_maps_objects_CeruleanBadgeHouse:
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

        # 	const_export CERULEANBADGEHOUSE_MIDDLE_AGED_MAN

        # 

        # LABEL: CeruleanBadgeHouse_Object
        # 	db $c ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  0, LAST_MAP, 10

        # 	warp_event  2,  7, LAST_MAP, 9

        # 	warp_event  3,  7, LAST_MAP, 9

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  5,  3, SPRITE_MIDDLE_AGED_MAN, STAY, RIGHT, TEXT_CERULEANBADGEHOUSE_MIDDLE_AGED_MAN

        # 

        # 	def_warps_to CERULEAN_BADGE_HOUSE


