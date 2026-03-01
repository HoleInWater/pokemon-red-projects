class Z80_audio_sfx_safari_zone_pa:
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
        # LABEL: SFX_Safari_Zone_PA_Ch5
        # 	duty_cycle 2

        # 	square_note 15, 15, 3, 1840

        # 	square_note 8, 6, 5, 1840

        # 	square_note 15, 15, 4, 1792

        # 	square_note 15, 7, 4, 1792

        # 	square_note 15, 4, 4, 1792

        # 	square_note 15, 2, 4, 1792

        # 	sound_ret


