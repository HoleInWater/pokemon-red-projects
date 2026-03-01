class Z80_data_maps_objects_SeafoamIslandsB4F:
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

        # 	const_export SEAFOAMISLANDSB4F_BOULDER1

        # 	const_export SEAFOAMISLANDSB4F_BOULDER2

        # 	const_export SEAFOAMISLANDSB4F_ARTICUNO

        # 

        # LABEL: SeafoamIslandsB4F_Object
        # 	db $7d ; border block

        # 

        # 	def_warp_events

        # 	warp_event 20, 17, SEAFOAM_ISLANDS_B3F, 6

        # 	warp_event 21, 17, SEAFOAM_ISLANDS_B3F, 7

        # 	warp_event 11,  7, SEAFOAM_ISLANDS_B3F, 2

        # 	warp_event 25,  4, SEAFOAM_ISLANDS_B3F, 3

        # 

        # 	def_bg_events

        # 	bg_event  9, 15, TEXT_SEAFOAMISLANDSB4F_BOULDERS_SIGN

        # 	bg_event 23,  1, TEXT_SEAFOAMISLANDSB4F_DANGER_SIGN

        # 

        # 	def_object_events

        # 	object_event  4, 15, SPRITE_BOULDER, STAY, NONE, TEXT_SEAFOAMISLANDSB4F_BOULDER1

        # 	object_event  5, 15, SPRITE_BOULDER, STAY, NONE, TEXT_SEAFOAMISLANDSB4F_BOULDER2

        # 	object_event  6,  1, SPRITE_BIRD, STAY, DOWN, TEXT_SEAFOAMISLANDSB4F_ARTICUNO, ARTICUNO, 50

        # 

        # 	def_warps_to SEAFOAM_ISLANDS_B4F


