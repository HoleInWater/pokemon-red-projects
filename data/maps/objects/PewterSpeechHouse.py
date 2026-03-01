class Z80_data_maps_objects_PewterSpeechHouse:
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

        # 	const_export PEWTERSPEECHHOUSE_GAMBLER

        # 	const_export PEWTERSPEECHHOUSE_YOUNGSTER

        # 

        # LABEL: PewterSpeechHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 6

        # 	warp_event  3,  7, LAST_MAP, 6

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  2,  3, SPRITE_GAMBLER, STAY, RIGHT, TEXT_PEWTERSPEECHHOUSE_GAMBLER

        # 	object_event  4,  5, SPRITE_YOUNGSTER, STAY, NONE, TEXT_PEWTERSPEECHHOUSE_YOUNGSTER

        # 

        # 	def_warps_to PEWTER_SPEECH_HOUSE


