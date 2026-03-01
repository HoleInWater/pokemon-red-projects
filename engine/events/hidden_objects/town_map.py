class Z80_engine_events_hidden_objects_town_map:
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
        # LABEL: TownMapText:
        # 	text_far _TownMapText

        # 	text_promptbutton

        # 	text_asm

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # self.GBPalWhiteOutWithDelay3()
        self.A = 0
        # 	ldh [hWY], a

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hAutoBGTransferEnabled], a

        # self.LoadFontTilePatterns()
        # 	farcall DisplayTownMap

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.DE = TextScriptEnd
        # Stack operation: push de
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        # Jump to CloseTextDisplay

