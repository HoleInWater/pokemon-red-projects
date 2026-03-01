class Z80_data_maps_objects_Route2TradeHouse:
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

        # 	const_export ROUTE2TRADEHOUSE_SCIENTIST

        # 	const_export ROUTE2TRADEHOUSE_GAMEBOY_KID

        # 

        # LABEL: Route2TradeHouse_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  7, LAST_MAP, 3

        # 	warp_event  3,  7, LAST_MAP, 3

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  2,  4, SPRITE_SCIENTIST, STAY, RIGHT, TEXT_ROUTE2TRADEHOUSE_SCIENTIST

        # 	object_event  4,  1, SPRITE_GAMEBOY_KID, STAY, DOWN, TEXT_ROUTE2TRADEHOUSE_GAMEBOY_KID

        # 

        # 	def_warps_to ROUTE_2_TRADE_HOUSE


