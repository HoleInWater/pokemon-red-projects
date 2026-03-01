class Z80_data_maps_objects_CeladonMartRoof:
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

        # 	const_export CELADONMARTROOF_SUPER_NERD

        # 	const_export CELADONMARTROOF_LITTLE_GIRL

        # 

        # LABEL: CeladonMartRoof_Object
        # 	db $42 ; border block

        # 

        # 	def_warp_events

        # 	warp_event 15,  2, CELADON_MART_5F, 1

        # 

        # 	def_bg_events

        # 	bg_event 10,  1, TEXT_CELADONMARTROOF_VENDING_MACHINE1

        # 	bg_event 11,  1, TEXT_CELADONMARTROOF_VENDING_MACHINE2

        # 	bg_event 12,  2, TEXT_CELADONMARTROOF_VENDING_MACHINE3

        # 	bg_event 13,  2, TEXT_CELADONMARTROOF_CURRENT_FLOOR_SIGN

        # 

        # 	def_object_events

        # 	object_event 10,  4, SPRITE_SUPER_NERD, STAY, LEFT, TEXT_CELADONMARTROOF_SUPER_NERD

        # 	object_event  5,  5, SPRITE_LITTLE_GIRL, WALK, ANY_DIR, TEXT_CELADONMARTROOF_LITTLE_GIRL

        # 

        # 	def_warps_to CELADON_MART_ROOF


