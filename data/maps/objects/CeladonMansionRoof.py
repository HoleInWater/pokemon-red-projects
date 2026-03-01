class Z80_data_maps_objects_CeladonMansionRoof:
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
        # LABEL: CeladonMansionRoof_Object
        # 	db $9 ; border block

        # 

        # 	def_warp_events

        # 	warp_event  6,  1, CELADON_MANSION_3F, 2

        # 	warp_event  2,  1, CELADON_MANSION_3F, 3

        # 	warp_event  2,  7, CELADON_MANSION_ROOF_HOUSE, 1

        # 

        # 	def_bg_events

        # 	bg_event  3,  7, TEXT_CELADONMANSIONROOF_HOUSE_SIGN

        # 

        # 	def_object_events

        # 

        # 	def_warps_to CELADON_MANSION_ROOF


