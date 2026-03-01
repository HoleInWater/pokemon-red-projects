class Z80_home_textbox:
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
        # ; function to draw various text boxes

        # ; INPUT:

        # ; [wTextBoxID] = text box ID

        # ; b, c = y, x cursor position (TWO_OPTION_MENU only)

        # LABEL: DisplayTextBoxID:
        # 	homecall_sf DisplayTextBoxID_

        return

