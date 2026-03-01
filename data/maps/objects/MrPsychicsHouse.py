class Z80_data_maps_objects_MrPsychicsHouse:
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

        # 	const_export MRPSYCHICSHOUSE_MR_PSYCHIC

        # 

        # LABEL: MrPsychicsHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 8

        # 	warp_event  3,  7, LAST_MAP, 8

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  5,  3, SPRITE_FISHING_GURU, STAY, LEFT, TEXT_MRPSYCHICSHOUSE_MR_PSYCHIC

        # 

        # 	def_warps_to MR_PSYCHICS_HOUSE


