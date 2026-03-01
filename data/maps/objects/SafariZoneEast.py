class Z80_data_maps_objects_SafariZoneEast:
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

        # 	const_export SAFARIZONEEAST_FULL_RESTORE

        # 	const_export SAFARIZONEEAST_MAX_RESTORE

        # 	const_export SAFARIZONEEAST_CARBOS

        # 	const_export SAFARIZONEEAST_TM_EGG_BOMB

        # 

        # LABEL: SafariZoneEast_Object
        # 	db $0 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  0,  4, SAFARI_ZONE_NORTH, 7

        # 	warp_event  0,  5, SAFARI_ZONE_NORTH, 8

        # 	warp_event  0, 22, SAFARI_ZONE_CENTER, 7

        # 	warp_event  0, 23, SAFARI_ZONE_CENTER, 7

        # 	warp_event 25,  9, SAFARI_ZONE_EAST_REST_HOUSE, 1

        # 

        # 	def_bg_events

        # 	bg_event 26, 10, TEXT_SAFARIZONEEAST_REST_HOUSE_SIGN

        # 	bg_event  6,  4, TEXT_SAFARIZONEEAST_TRAINER_TIPS

        # 	bg_event  5, 23, TEXT_SAFARIZONEEAST_SIGN

        # 

        # 	def_object_events

        # 	object_event 21, 10, SPRITE_POKE_BALL, STAY, NONE, TEXT_SAFARIZONEEAST_FULL_RESTORE, FULL_RESTORE

        # 	object_event  3,  7, SPRITE_POKE_BALL, STAY, NONE, TEXT_SAFARIZONEEAST_MAX_RESTORE, MAX_POTION

        # 	object_event 20, 13, SPRITE_POKE_BALL, STAY, NONE, TEXT_SAFARIZONEEAST_CARBOS, CARBOS

        # 	object_event 15, 12, SPRITE_POKE_BALL, STAY, NONE, TEXT_SAFARIZONEEAST_TM_EGG_BOMB, TM_EGG_BOMB

        # 

        # 	def_warps_to SAFARI_ZONE_EAST


