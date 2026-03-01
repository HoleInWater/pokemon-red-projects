class Z80_data_maps_objects_SSAnne2F:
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

        # 	const_export SSANNE2F_WAITER

        # 	const_export SSANNE2F_RIVAL

        # 

        # LABEL: SSAnne2F_Object
        # 	db $c ; border block

        # 

        # 	def_warp_events

        # 	warp_event  9, 11, SS_ANNE_2F_ROOMS, 1

        # 	warp_event 13, 11, SS_ANNE_2F_ROOMS, 3

        # 	warp_event 17, 11, SS_ANNE_2F_ROOMS, 5

        # 	warp_event 21, 11, SS_ANNE_2F_ROOMS, 7

        # 	warp_event 25, 11, SS_ANNE_2F_ROOMS, 9

        # 	warp_event 29, 11, SS_ANNE_2F_ROOMS, 11

        # 	warp_event  2,  4, SS_ANNE_1F, 9

        # 	warp_event  2, 12, SS_ANNE_3F, 2

        # 	warp_event 36,  4, SS_ANNE_CAPTAINS_ROOM, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  3,  7, SPRITE_WAITER, WALK, UP_DOWN, TEXT_SSANNE2F_WAITER

        # 	object_event 36,  4, SPRITE_BLUE, STAY, DOWN, TEXT_SSANNE2F_RIVAL, OPP_RIVAL1, 1

        # 

        # 	def_warps_to SS_ANNE_2F


