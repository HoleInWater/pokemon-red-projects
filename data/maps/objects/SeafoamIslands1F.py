class Z80_data_maps_objects_SeafoamIslands1F:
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

        # 	const_export SEAFOAMISLANDS1F_BOULDER1

        # 	const_export SEAFOAMISLANDS1F_BOULDER2

        # 

        # LABEL: SeafoamIslands1F_Object
        # 	db $7d ; border block

        # 

        # 	def_warp_events

        # 	warp_event  4, 17, LAST_MAP, 1

        # 	warp_event  5, 17, LAST_MAP, 1

        # 	warp_event 26, 17, LAST_MAP, 2

        # 	warp_event 27, 17, LAST_MAP, 2

        # 	warp_event  7,  5, SEAFOAM_ISLANDS_B1F, 2

        # 	warp_event 25,  3, SEAFOAM_ISLANDS_B1F, 7

        # 	warp_event 23, 15, SEAFOAM_ISLANDS_B1F, 5

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event 18, 10, SPRITE_BOULDER, STAY, BOULDER_MOVEMENT_BYTE_2, TEXT_SEAFOAMISLANDS1F_BOULDER1

        # 	object_event 26,  7, SPRITE_BOULDER, STAY, BOULDER_MOVEMENT_BYTE_2, TEXT_SEAFOAMISLANDS1F_BOULDER2

        # 

        # 	def_warps_to SEAFOAM_ISLANDS_1F

        # 

        # 	; holes

        # 	warp_to 17, 6, SEAFOAM_ISLANDS_1F_WIDTH

        # 	warp_to 24, 6, SEAFOAM_ISLANDS_1F_WIDTH


