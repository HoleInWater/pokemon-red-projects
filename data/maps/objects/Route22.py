class Z80_data_maps_objects_Route22:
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

        # 	const_export ROUTE22_RIVAL1

        # 	const_export ROUTE22_RIVAL2

        # 

        # LABEL: Route22_Object
        # 	db $2c ; border block

        # 

        # 	def_warp_events

        # 	warp_event  8,  5, ROUTE_22_GATE, 1

        # 

        # 	def_bg_events

        # 	bg_event  7, 11, TEXT_ROUTE22_POKEMON_LEAGUE_SIGN

        # 

        # 	def_object_events

        # 	object_event 25,  5, SPRITE_BLUE, STAY, NONE, TEXT_ROUTE22_RIVAL1

        # 	object_event 25,  5, SPRITE_BLUE, STAY, NONE, TEXT_ROUTE22_RIVAL2

        # 

        # 	def_warps_to ROUTE_22


