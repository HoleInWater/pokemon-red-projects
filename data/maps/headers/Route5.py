class Z80_data_maps_headers_Route5:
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
        # 	map_header Route5, ROUTE_5, OVERWORLD, NORTH | SOUTH

        # 	connection north, CeruleanCity, CERULEAN_CITY, -5

        # 	connection south, SaffronCity, SAFFRON_CITY, -5

        # 	end_map_header


