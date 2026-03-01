class Z80_data_maps_objects_Museum1F:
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

        # 	const_export MUSEUM1F_SCIENTIST1

        # 	const_export MUSEUM1F_GAMBLER

        # 	const_export MUSEUM1F_SCIENTIST2

        # 	const_export MUSEUM1F_SCIENTIST3

        # 	const_export MUSEUM1F_OLD_AMBER

        # 

        # LABEL: Museum1F_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event 10,  7, LAST_MAP, 1

        # 	warp_event 11,  7, LAST_MAP, 1

        # 	warp_event 16,  7, LAST_MAP, 2

        # 	warp_event 17,  7, LAST_MAP, 2

        # 	warp_event  7,  7, MUSEUM_2F, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event 12,  4, SPRITE_SCIENTIST, STAY, LEFT, TEXT_MUSEUM1F_SCIENTIST1

        # 	object_event  1,  4, SPRITE_GAMBLER, STAY, NONE, TEXT_MUSEUM1F_GAMBLER

        # 	object_event 15,  2, SPRITE_SCIENTIST, STAY, DOWN, TEXT_MUSEUM1F_SCIENTIST2

        # 	object_event 17,  4, SPRITE_SCIENTIST, STAY, NONE, TEXT_MUSEUM1F_SCIENTIST3

        # 	object_event 16,  2, SPRITE_OLD_AMBER, STAY, NONE, TEXT_MUSEUM1F_OLD_AMBER

        # 

        # 	def_warps_to MUSEUM_1F


