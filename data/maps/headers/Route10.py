class Z80_data_maps_headers_Route10:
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
        # 	map_header Route10, ROUTE_10, OVERWORLD, SOUTH | WEST

        # 	connection south, LavenderTown, LAVENDER_TOWN, 0

        # 	connection west, Route9, ROUTE_9, 0

        # 	end_map_header


