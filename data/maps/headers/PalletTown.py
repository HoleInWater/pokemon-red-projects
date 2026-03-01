class Z80_data_maps_headers_PalletTown:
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
        # 	map_header PalletTown, PALLET_TOWN, OVERWORLD, NORTH | SOUTH

        # 	connection north, Route1, ROUTE_1, 0

        # 	connection south, Route21, ROUTE_21, 0

        # 	end_map_header


