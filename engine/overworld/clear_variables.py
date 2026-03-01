class Z80_engine_overworld_clear_variables:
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
        # LABEL: ClearVariablesOnEnterMap:
        self.A = SCREEN_HEIGHT_PX
        # 	ldh [hWY], a

        # 	ldh [rWY], a

        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	ld [wStepCounter], a

        # 	ld [wLoneAttackNo], a

        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyReleased], a

        # 	ldh [hJoyHeld], a

        # 	ld [wActionResultOrTookBattleTurn], a

        # 	ld [wUnusedMapVariable], a

        self.HL = wCardKeyDoorY
        # 	ld [hli], a

        # 	ld [hl], a

        self.HL = wWhichTrade
        self.BC = wStandingOnWarpPadOrHole - wWhichTrade
        # self.FillMemory()
        return

