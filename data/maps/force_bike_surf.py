class Z80_data_maps_force_bike_surf:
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
        # MACRO force_bike_surf

        # 	db \1, \3, \2

        # ENDM

        # 

        # LABEL: ForcedBikeOrSurfMaps
        # 	; map id, x, y

        # 	force_bike_surf ROUTE_16,            17, 10

        # 	force_bike_surf ROUTE_16,            17, 11

        # 	force_bike_surf ROUTE_18,            33,  8

        # 	force_bike_surf ROUTE_18,            33,  9

        # 	force_bike_surf SEAFOAM_ISLANDS_B3F, 18,  7

        # 	force_bike_surf SEAFOAM_ISLANDS_B3F, 19,  7

        # 	force_bike_surf SEAFOAM_ISLANDS_B4F,  4, 14

        # 	force_bike_surf SEAFOAM_ISLANDS_B4F,  5, 14

        # 	db -1 ; end


