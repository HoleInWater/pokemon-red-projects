class Z80_data_maps_rest_house_maps:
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
        # LABEL: SafariZoneRestHouses
        # 	db SAFARI_ZONE_WEST_REST_HOUSE

        # 	db SAFARI_ZONE_EAST_REST_HOUSE

        # 	db SAFARI_ZONE_NORTH_REST_HOUSE

        # 	db -1 ; end


