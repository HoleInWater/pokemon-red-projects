class Z80_gfx_version:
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
        # LABEL: Version_GFX
        # IF DEF(_RED)

        # 	INCBIN "gfx/title/red_version.1bpp" ; 10 tiles

        # ENDC

        # IF DEF(_BLUE)

        # 	INCBIN "gfx/title/blue_version.1bpp" ; 8 tiles

        # ENDC

        # LABEL: Version_GFXEnd

