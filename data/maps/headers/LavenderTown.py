class Z80_data_maps_headers_LavenderTown:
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
        # 	map_header LavenderTown, LAVENDER_TOWN, OVERWORLD, NORTH | SOUTH | WEST

        # 	connection north, Route10, ROUTE_10, 0

        # 	connection south, Route12, ROUTE_12, 0

        # 	connection west, Route8, ROUTE_8, 0

        # 	end_map_header


