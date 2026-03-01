class Z80_engine_events_display_pokedex:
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
        # LABEL: _DisplayPokedex:
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # 	predef ShowPokedexData

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.ReloadMapData()
        self.C = 10
        # self.DelayFrames()
        # 	predef IndexToPokedex

        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = FLAG_SET
        self.HL = wPokedexSeen
        # 	predef FlagActionPredef

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        return

