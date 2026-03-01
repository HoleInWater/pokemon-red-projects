class Z80_engine_link_print_waiting_text:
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
        # LABEL: PrintWaitingText:
        # 	hlcoord 3, 10

        self.B = 1
        self.C = 11
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to z, .trade
        # ; battle

        # self.TextBoxBorder()
        # Jump to .border_done
        # .trade

        # self.CableClub_TextBoxBorder()
        # .border_done

        # 	hlcoord 4, 11

        self.DE = WaitingText
        # self.PlaceString()
        self.C = 50
        # Jump to DelayFrames
        # 

        # LABEL: WaitingText
        # 	db "Waiting...!@"


