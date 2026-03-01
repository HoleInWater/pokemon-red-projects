class Z80_data_maps_objects_LoreleisRoom:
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

        # 	const_export LORELEISROOM_LORELEI

        # 

        # LABEL: LoreleisRoom_Object
        # 	db $3 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  4, 11, INDIGO_PLATEAU_LOBBY, 3

        # 	warp_event  5, 11, INDIGO_PLATEAU_LOBBY, 3

        # 	warp_event  4,  0, BRUNOS_ROOM, 1

        # 	warp_event  5,  0, BRUNOS_ROOM, 2

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  5,  2, SPRITE_LORELEI, STAY, DOWN, TEXT_LORELEISROOM_LORELEI, OPP_LORELEI, 1

        # 

        # 	def_warps_to LORELEIS_ROOM


