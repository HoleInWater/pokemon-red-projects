class Z80_data_maps_objects_CeruleanTradeHouse:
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

        # 	const_export CERULEANTRADEHOUSE_GRANNY

        # 	const_export CERULEANTRADEHOUSE_GAMBLER

        # 

        # LABEL: CeruleanTradeHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 2

        # 	warp_event  3,  7, LAST_MAP, 2

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  5,  4, SPRITE_GRANNY, STAY, LEFT, TEXT_CERULEANTRADEHOUSE_GRANNY

        # 	object_event  1,  2, SPRITE_GAMBLER, STAY, NONE, TEXT_CERULEANTRADEHOUSE_GAMBLER

        # 

        # 	def_warps_to CERULEAN_TRADE_HOUSE


