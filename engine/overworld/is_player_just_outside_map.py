class Z80_engine_overworld_is_player_just_outside_map:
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
        # ; returns whether the player is one tile outside the map in Z

        # LABEL: IsPlayerJustOutsideMap
        self.A = [wYCoord]
        self.B = self.A
        self.A = [wCurMapHeight]
        # self..compareCoordWithMapDimension()
        # 	ret z

        self.A = [wXCoord]
        self.B = self.A
        self.A = [wCurMapWidth]
        # .compareCoordWithMapDimension

        # 	add a

        # Compare A with b
        # 	ret z

        self.B = (self.B + 1) & 0xFF
        return

