class Z80_data_maps_headers_CeruleanCity:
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
        # 	map_header CeruleanCity, CERULEAN_CITY, OVERWORLD, NORTH | SOUTH | WEST | EAST

        # 	connection north, Route24, ROUTE_24, 5

        # 	connection south, Route5, ROUTE_5, 5

        # 	connection west, Route4, ROUTE_4, 4

        # 	connection east, Route9, ROUTE_9, 4

        # 	end_map_header


