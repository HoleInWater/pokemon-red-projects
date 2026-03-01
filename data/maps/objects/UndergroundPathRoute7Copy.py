class Z80_data_maps_objects_UndergroundPathRoute7Copy:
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

        # 	const_export UNDERGROUNDPATHROUTE7COPY_UNUSED_GIRL

        # 	const_export UNDERGROUNDPATHROUTE7COPY_UNUSED_MIDDLE_AGED_MAN

        # 

        # LABEL: UndergroundPathRoute7Copy_Object
        # 	db $a ; border block

        # 

        # 	def_warp_events

        # 	warp_event  3,  7, LAST_MAP, 6

        # 	warp_event  4,  7, LAST_MAP, 6

        # 	warp_event  4,  4, UNDERGROUND_PATH_WEST_EAST, 1

        # 

        # 	def_bg_events

        # 

        # 	def_object_events

        # 	object_event  3,  2, SPRITE_GIRL, STAY, NONE, TEXT_UNDERGROUNDPATHROUTE7COPY_UNUSED_GIRL

        # 	object_event  2,  4, SPRITE_MIDDLE_AGED_MAN, STAY, NONE, TEXT_UNDERGROUNDPATHROUTE7COPY_UNUSED_MIDDLE_AGED_MAN

        # 

        # 	def_warps_to UNDERGROUND_PATH_ROUTE_7_COPY


