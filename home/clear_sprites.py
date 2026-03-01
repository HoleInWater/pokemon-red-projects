class Z80_home_clear_sprites:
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
        # LABEL: ClearSprites:
        self.A = 0
        self.HL = wShadowOAM
        self.B = wShadowOAMEnd - wShadowOAM
        # .loop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: HideSprites:
        self.A = 160
        self.HL = wShadowOAM
        self.DE = 4
        self.B = 40
        # .loop

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return

