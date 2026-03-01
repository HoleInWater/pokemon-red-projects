class Z80_data_maps_objects_SafariZoneWestRestHouse:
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

        # 	const_export SAFARIZONEWESTRESTHOUSE_SCIENTIST

        # 	const_export SAFARIZONEWESTRESTHOUSE_COOLTRAINER_M

        # 	const_export SAFARIZONEWESTRESTHOUSE_SILPH_WORKER_F

        # 

        # LABEL: SafariZoneWestRestHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, SAFARI_ZONE_WEST, 8

        # 	warp_event  3,  7, SAFARI_ZONE_WEST, 8

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  4,  4, SPRITE_SCIENTIST, WALK, ANY_DIR, TEXT_SAFARIZONEWESTRESTHOUSE_SCIENTIST

        # 	object_event  0,  2, SPRITE_COOLTRAINER_M, STAY, RIGHT, TEXT_SAFARIZONEWESTRESTHOUSE_COOLTRAINER_M

        # 	object_event  6,  2, SPRITE_SILPH_WORKER_F, STAY, DOWN, TEXT_SAFARIZONEWESTRESTHOUSE_SILPH_WORKER_F

        # 

        # 	def_warps_to SAFARI_ZONE_WEST_REST_HOUSE


