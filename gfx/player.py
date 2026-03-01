class Z80_gfx_player:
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
        # RedPicFront:: INCBIN "gfx/player/red.pic"

        # ShrinkPic1::  INCBIN "gfx/player/shrink1.pic"

        # ShrinkPic2::  INCBIN "gfx/player/shrink2.pic"


