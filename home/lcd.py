class Z80_home_lcd:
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
        # LABEL: DisableLCD:
        self.A = 0
        # 	ldh [rIF], a

        # 	ldh a, [rIE]

        self.B = self.A
        # 	res B_IE_VBLANK, a

        # 	ldh [rIE], a

        # 

        # .wait

        # 	ldh a, [rLY]

        # Compare A with LY_VBLANK + 1
        # Jump to nz, .wait
        # 

        # 	ldh a, [rLCDC]

        self.A = self.A & ~LCDC_ON
        # 	ldh [rLCDC], a

        self.A = self.B
        # 	ldh [rIE], a

        return
        # 

        # LABEL: EnableLCD:
        # 	ldh a, [rLCDC]

        # 	set B_LCDC_ENABLE, a

        # 	ldh [rLCDC], a

        return

