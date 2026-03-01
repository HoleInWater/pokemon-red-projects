class Z80_data_maps_objects_TradeCenter:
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

        # 	const_export TRADECENTER_OPPONENT

        # 

        # LABEL: TradeCenter_Object
        # 	db $e ; border block

        # 

        # 	def_warp_events

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  2,  2, SPRITE_RED, STAY, ANY_DIR, TEXT_TRADECENTER_OPPONENT

        # 

        # 	def_warps_to TRADE_CENTER


