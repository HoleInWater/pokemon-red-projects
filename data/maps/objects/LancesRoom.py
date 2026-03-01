class Z80_data_maps_objects_LancesRoom:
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

        # 	const_export LANCESROOM_LANCE

        # 

        # LABEL: LancesRoom_Object
        # 	db $3 ; border block

        # 

        # 	def_warp_events

        # 	warp_event 24, 16, AGATHAS_ROOM, 3

        # 	warp_event  5,  0, CHAMPIONS_ROOM, 1

        # 	warp_event  6,  0, CHAMPIONS_ROOM, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  6,  1, SPRITE_LANCE, STAY, DOWN, TEXT_LANCESROOM_LANCE, OPP_LANCE, 1

        # 

        # 	def_warps_to LANCES_ROOM


