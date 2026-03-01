class Z80_gfx_trade:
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
        # LABEL: TradingAnimationGraphics
        # INCBIN "gfx/trade/game_boy.2bpp"

        # INCBIN "gfx/trade/link_cable.2bpp"

        # LABEL: TradingAnimationGraphicsEnd
        # 

        # TradingAnimationGraphics2: INCBIN "gfx/trade/cable_ball.2bpp"

        # LABEL: TradingAnimationGraphics2End

