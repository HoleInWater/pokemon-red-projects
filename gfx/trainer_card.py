class Z80_gfx_trainer_card:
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
        # TrainerInfoTextBoxTileGraphics:  INCBIN "gfx/trainer_card/trainer_info.2bpp"

        # LABEL: TrainerInfoTextBoxTileGraphicsEnd
        # 

        # BlankLeaderNames: INCBIN "gfx/trainer_card/blank_leader_names.2bpp"

        # 

        # CircleTile: INCBIN "gfx/trainer_card/circle_tile.2bpp"

        # 

        # BadgeNumbersTileGraphics: INCBIN "gfx/trainer_card/badge_numbers.2bpp"


