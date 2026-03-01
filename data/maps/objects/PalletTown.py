class Z80_data_maps_objects_PalletTown:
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

        # 	const_export PALLETTOWN_OAK

        # 	const_export PALLETTOWN_GIRL

        # 	const_export PALLETTOWN_FISHER

        # 

        # LABEL: PalletTown_Object
        # 	db $b ; border block

        # 

        # 	def_warp_events

        # 	warp_event  5,  5, REDS_HOUSE_1F, 1

        # 	warp_event 13,  5, BLUES_HOUSE, 1

        # 	warp_event 12, 11, OAKS_LAB, 2

        # 

        # 	def_bg_events

        # 	bg_event 13, 13, TEXT_PALLETTOWN_OAKSLAB_SIGN

        # 	bg_event  7,  9, TEXT_PALLETTOWN_SIGN

        # 	bg_event  3,  5, TEXT_PALLETTOWN_PLAYERSHOUSE_SIGN

        # 	bg_event 11,  5, TEXT_PALLETTOWN_RIVALSHOUSE_SIGN

        # 

        # 	def_object_events

        # 	object_event  8,  5, SPRITE_OAK, STAY, NONE, TEXT_PALLETTOWN_OAK

        # 	object_event  3,  8, SPRITE_GIRL, WALK, ANY_DIR, TEXT_PALLETTOWN_GIRL

        # 	object_event 11, 14, SPRITE_FISHER, WALK, ANY_DIR, TEXT_PALLETTOWN_FISHER

        # 

        # 	def_warps_to PALLET_TOWN


