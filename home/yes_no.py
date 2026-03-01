class Z80_home_yes_no:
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
        # ; displays yes/no choice

        # ; yes -> set carry

        # LABEL: YesNoChoice:
        # self.SaveScreenTilesToBuffer1()
        # self.InitYesNoTextBoxParameters()
        # Jump to DisplayYesNoChoice
        # 

        # LABEL: TwoOptionMenu:
        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.InitYesNoTextBoxParameters()
        # Jump to DisplayTextBoxID
        # 

        # LABEL: InitYesNoTextBoxParameters:
        self.A = 0  #  YES_NO_MENU
        # 	ld [wTwoOptionMenuID], a

        # 	hlcoord 14, 7

        # 	lb bc, 8, 15

        return
        # 

        # LABEL: YesNoChoicePokeCenter:
        # self.SaveScreenTilesToBuffer1()
        self.A = HEAL_CANCEL_MENU
        # 	ld [wTwoOptionMenuID], a

        # 	hlcoord 11, 6

        # 	lb bc, 8, 12

        # Jump to DisplayYesNoChoice
        # 

        # LABEL: WideYesNoChoice:
        # self.SaveScreenTilesToBuffer1()
        self.A = WIDE_YES_NO_MENU
        # 	ld [wTwoOptionMenuID], a

        # 	hlcoord 12, 7

        # 	lb bc, 8, 13

        # 

        # LABEL: DisplayYesNoChoice:
        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # Jump to LoadScreenTilesFromBuffer1

