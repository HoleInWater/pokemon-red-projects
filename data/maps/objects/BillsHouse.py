class Z80_data_maps_objects_BillsHouse:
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

        # 	const_export BILLSHOUSE_BILL_POKEMON

        # 	const_export BILLSHOUSE_BILL1

        # 	const_export BILLSHOUSE_BILL2

        # 

        # LABEL: BillsHouse_Object
        # 	db $d ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 1

        # 	warp_event  3,  7, LAST_MAP, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  6,  5, SPRITE_MONSTER, STAY, NONE, TEXT_BILLSHOUSE_BILL_POKEMON

        # 	object_event  4,  4, SPRITE_SUPER_NERD, STAY, NONE, TEXT_BILLSHOUSE_BILL_SS_TICKET

        # 	object_event  6,  5, SPRITE_SUPER_NERD, STAY, NONE, TEXT_BILLSHOUSE_BILL_CHECK_OUT_MY_RARE_POKEMON

        # 

        # 	def_warps_to BILLS_HOUSE


