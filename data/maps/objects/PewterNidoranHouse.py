class Z80_data_maps_objects_PewterNidoranHouse:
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

        # 	const_export PEWTERNIDORANHOUSE_NIDORAN

        # 	const_export PEWTERNIDORANHOUSE_LITTLE_BOY

        # 	const_export PEWTERNIDORANHOUSE_MIDDLE_AGED_MAN

        # 

        # LABEL: PewterNidoranHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 4

        # 	warp_event  3,  7, LAST_MAP, 4

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  4,  5, SPRITE_MONSTER, STAY, LEFT, TEXT_PEWTERNIDORANHOUSE_NIDORAN

        # 	object_event  3,  5, SPRITE_LITTLE_BOY, STAY, RIGHT, TEXT_PEWTERNIDORANHOUSE_LITTLE_BOY

        # 	object_event  1,  2, SPRITE_MIDDLE_AGED_MAN, STAY, NONE, TEXT_PEWTERNIDORANHOUSE_MIDDLE_AGED_MAN

        # 

        # 	def_warps_to PEWTER_NIDORAN_HOUSE


