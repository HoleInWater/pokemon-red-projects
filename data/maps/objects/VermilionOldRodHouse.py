class Z80_data_maps_objects_VermilionOldRodHouse:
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

        # 	const_export VERMILIONOLDRODHOUSE_FISHING_GURU

        # 

        # LABEL: VermilionOldRodHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 9

        # 	warp_event  3,  7, LAST_MAP, 9

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  2,  4, SPRITE_FISHING_GURU, STAY, RIGHT, TEXT_VERMILIONOLDRODHOUSE_FISHING_GURU

        # 

        # 	def_warps_to VERMILION_OLD_ROD_HOUSE


