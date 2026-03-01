class Z80_home_update_sprites:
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
        # LABEL: UpdateSprites:
        self.A = [wUpdateSpritesEnabled]
        self.A = (self.A - 1) & 0xFF
        # 	ret nz

        # 	homecall _UpdateSprites

        return

