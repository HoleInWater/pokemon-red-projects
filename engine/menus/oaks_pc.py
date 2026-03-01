class Z80_engine_menus_oaks_pc:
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
        # LABEL: OpenOaksPC
        # self.SaveScreenTilesToBuffer2()
        self.HL = AccessedOaksPCText
        # self.PrintText()
        self.HL = GetDexRatedText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .closePC
        # 	predef DisplayDexRating

        # .closePC

        self.HL = ClosedOaksPCText
        # self.PrintText()
        # Jump to LoadScreenTilesFromBuffer2
        # 

        # LABEL: GetDexRatedText
        # 	text_far _GetDexRatedText

        # 	text_end

        # 

        # LABEL: ClosedOaksPCText
        # 	text_far _ClosedOaksPCText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: AccessedOaksPCText
        # 	text_far _AccessedOaksPCText

        # 	text_end


