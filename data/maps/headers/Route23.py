class Z80_data_maps_headers_Route23:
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
        # 	map_header Route23, ROUTE_23, PLATEAU, NORTH | SOUTH

        # 	connection north, IndigoPlateau, INDIGO_PLATEAU, 0

        # 	connection south, Route22, ROUTE_22, 0 ; unnecessary

        # 	end_map_header


