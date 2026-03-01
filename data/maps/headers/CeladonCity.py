class Z80_data_maps_headers_CeladonCity:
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
        # 	map_header CeladonCity, CELADON_CITY, OVERWORLD, WEST | EAST

        # 	connection west, Route16, ROUTE_16, 4

        # 	connection east, Route7, ROUTE_7, 4

        # 	end_map_header


