class Z80_data_maps_headers_Route24:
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
        # 	map_header Route24, ROUTE_24, OVERWORLD, SOUTH | EAST

        # 	connection south, CeruleanCity, CERULEAN_CITY, -5

        # 	connection east, Route25, ROUTE_25, 0

        # 	end_map_header


