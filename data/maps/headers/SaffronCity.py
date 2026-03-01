class Z80_data_maps_headers_SaffronCity:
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
        # 	map_header SaffronCity, SAFFRON_CITY, OVERWORLD, NORTH | SOUTH | WEST | EAST

        # 	connection north, Route5, ROUTE_5, 5

        # 	connection south, Route6, ROUTE_6, 5

        # 	connection west, Route7, ROUTE_7, 4

        # 	connection east, Route8, ROUTE_8, 4

        # 	end_map_header


