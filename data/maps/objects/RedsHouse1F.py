class Z80_data_maps_objects_RedsHouse1F:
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

        # 	const_export REDSHOUSE1F_MOM

        # 

        # LABEL: RedsHouse1F_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 1

        # 	warp_event  3,  7, LAST_MAP, 1

        # 	warp_event  7,  1, REDS_HOUSE_2F, 1

        # 

        # 	def_bg_events

        # 	bg_event  3,  1, TEXT_REDSHOUSE1F_TV

        # 

        # 	def_object_events

        # 	object_event  5,  4, SPRITE_MOM, STAY, LEFT, TEXT_REDSHOUSE1F_MOM

        # 

        # 	def_warps_to REDS_HOUSE_1F


