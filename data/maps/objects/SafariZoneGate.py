class Z80_data_maps_objects_SafariZoneGate:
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

        # 	const_export SAFARIZONEGATE_SAFARI_ZONE_WORKER1

        # 	const_export SAFARIZONEGATE_SAFARI_ZONE_WORKER2

        # 

        # LABEL: SafariZoneGate_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  5, LAST_MAP, 5

        # 	warp_event  4,  5, LAST_MAP, 5

        # 	warp_event  3,  0, SAFARI_ZONE_CENTER, 1

        # 	warp_event  4,  0, SAFARI_ZONE_CENTER, 2

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  6,  2, SPRITE_SAFARI_ZONE_WORKER, STAY, LEFT, TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER1

        # 	object_event  1,  4, SPRITE_SAFARI_ZONE_WORKER, STAY, RIGHT, TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER2

        # 

        # 	def_warps_to SAFARI_ZONE_GATE


