class Z80_data_maps_objects_RocketHideoutElevator:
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
        # LABEL: RocketHideoutElevator_Object
        # 	db $f ; border block

        # 

        # 	def_warp_events

        # 	warp_event  2,  1, ROCKET_HIDEOUT_B1F, 3

        # 	warp_event  3,  1, ROCKET_HIDEOUT_B1F, 5

        # 

        # 	def_bg_events

        # 	bg_event  1,  1, TEXT_ROCKETHIDEOUTELEVATOR

        # 

        # 	def_object_events

        # 

        # 	def_warps_to ROCKET_HIDEOUT_ELEVATOR


