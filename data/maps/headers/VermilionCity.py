class Z80_data_maps_headers_VermilionCity:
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
        # 	map_header VermilionCity, VERMILION_CITY, OVERWORLD, NORTH | EAST

        # 	connection north, Route6, ROUTE_6, 5

        # 	connection east, Route11, ROUTE_11, 4

        # 	end_map_header


