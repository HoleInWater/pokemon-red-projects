class Z80_engine_play_time:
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
        # LABEL: TrackPlayTime:
        # self.CountDownIgnoreInputBitReset()
        self.A = [wStatusFlags6]
        # 	bit BIT_GAME_TIMER_COUNTING, a

        # 	ret z

        self.A = [wPlayTimeMaxed]
        self.A = self.A & self.A
        # 	ret nz

        self.A = [wPlayTimeFrames]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wPlayTimeFrames], a

        # Compare A with 60
        # 	ret nz

        self.A = 0
        # 	ld [wPlayTimeFrames], a

        self.A = [wPlayTimeSeconds]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wPlayTimeSeconds], a

        # Compare A with 60
        # 	ret nz

        self.A = 0
        # 	ld [wPlayTimeSeconds], a

        self.A = [wPlayTimeMinutes]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wPlayTimeMinutes], a

        # Compare A with 60
        # 	ret nz

        self.A = 0
        # 	ld [wPlayTimeMinutes], a

        self.A = [wPlayTimeHours]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wPlayTimeHours], a

        # Compare A with $ff
        # 	ret nz

        self.A = 0xff
        # 	ld [wPlayTimeMaxed], a

        return
        # 

        # LABEL: CountDownIgnoreInputBitReset
        self.A = [wIgnoreInputCounter]
        self.A = self.A & self.A
        # Jump to nz, .decrement
        self.A = 0xff
        # Jump to .continue
        # .decrement

        self.A = (self.A - 1) & 0xFF
        # .continue

        # 	ld [wIgnoreInputCounter], a

        self.A = self.A & self.A
        # 	ret nz

        self.A = [wStatusFlags5]
        # 	res BIT_UNKNOWN_5_1, a

        # 	res BIT_UNKNOWN_5_2, a

        # 	bit BIT_DISABLE_JOYPAD, a

        # 	res BIT_DISABLE_JOYPAD, a

        # 	ld [wStatusFlags5], a

        # 	ret z

        self.A = 0
        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyHeld], a

        return

