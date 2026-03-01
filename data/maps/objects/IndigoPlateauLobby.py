class Z80_data_maps_objects_IndigoPlateauLobby:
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

        # 	const_export INDIGOPLATEAULOBBY_NURSE

        # 	const_export INDIGOPLATEAULOBBY_GYM_GUIDE

        # 	const_export INDIGOPLATEAULOBBY_COOLTRAINER_F

        # 	const_export INDIGOPLATEAULOBBY_CLERK

        # 	const_export INDIGOPLATEAULOBBY_LINK_RECEPTIONIST

        # 

        # LABEL: IndigoPlateauLobby_Object
        # 	db $0 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  7, 11, LAST_MAP, 1

        # 	warp_event  8, 11, LAST_MAP, 2

        # 	warp_event  8,  0, LORELEIS_ROOM, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  7,  5, SPRITE_NURSE, STAY, DOWN, TEXT_INDIGOPLATEAULOBBY_NURSE

        # 	object_event  4,  9, SPRITE_GYM_GUIDE, STAY, RIGHT, TEXT_INDIGOPLATEAULOBBY_GYM_GUIDE

        # 	object_event  5,  1, SPRITE_COOLTRAINER_F, STAY, DOWN, TEXT_INDIGOPLATEAULOBBY_COOLTRAINER_F

        # 	object_event  0,  5, SPRITE_CLERK, STAY, RIGHT, TEXT_INDIGOPLATEAULOBBY_CLERK

        # 	object_event 13,  6, SPRITE_LINK_RECEPTIONIST, STAY, DOWN, TEXT_INDIGOPLATEAULOBBY_LINK_RECEPTIONIST

        # 

        # 	def_warps_to INDIGO_PLATEAU_LOBBY


