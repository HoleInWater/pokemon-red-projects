class Z80_data_maps_objects_FuchsiaMeetingRoom:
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

        # 	const_export FUCHSIAMEETINGROOM_SAFARI_ZONE_WORKER1

        # 	const_export FUCHSIAMEETINGROOM_SAFARI_ZONE_WORKER2

        # 	const_export FUCHSIAMEETINGROOM_SAFARI_ZONE_WORKER3

        # 

        # LABEL: FuchsiaMeetingRoom_Object
        # 	db $17 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  4,  7, LAST_MAP, 7

        # 	warp_event  5,  7, LAST_MAP, 7

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  4,  1, SPRITE_SAFARI_ZONE_WORKER, STAY, DOWN, TEXT_FUCHSIAMEETINGROOM_SAFARI_ZONE_WORKER1

        # 	object_event  0,  2, SPRITE_SAFARI_ZONE_WORKER, STAY, UP, TEXT_FUCHSIAMEETINGROOM_SAFARI_ZONE_WORKER2

        # 	object_event 10,  1, SPRITE_SAFARI_ZONE_WORKER, STAY, DOWN, TEXT_FUCHSIAMEETINGROOM_SAFARI_ZONE_WORKER3

        # 

        # 	def_warps_to FUCHSIA_MEETING_ROOM


