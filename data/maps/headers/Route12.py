class Z80_data_maps_headers_Route12:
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
        # 	map_header Route12, ROUTE_12, OVERWORLD, NORTH | SOUTH | WEST

        # 	connection north, LavenderTown, LAVENDER_TOWN, 0

        # 	connection south, Route13, ROUTE_13, -20

        # 	connection west, Route11, ROUTE_11, 27

        # 	end_map_header


