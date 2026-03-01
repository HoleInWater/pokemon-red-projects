class Z80_audio_sfx_cry20_2:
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
        # LABEL: SFX_Cry20_2_Ch5
        # 	duty_cycle_pattern 3, 3, 0, 0

        # 	square_note 13, 15, 1, 1297

        # 	square_note 13, 14, 1, 1301

        # 	square_note 13, 14, 1, 1297

        # 	square_note 8, 13, 1, 1297

        # 	sound_ret

        # 

        # LABEL: SFX_Cry20_2_Ch6
        # 	duty_cycle_pattern 0, 1, 1, 1

        # 	square_note 12, 14, 1, 1292

        # 	square_note 12, 13, 1, 1296

        # 	square_note 14, 12, 1, 1292

        # 	square_note 8, 12, 1, 1290

        # 	sound_ret

        # 

        # LABEL: SFX_Cry20_2_Ch8
        # 	noise_note 14, 15, 2, 101

        # 	noise_note 13, 14, 2, 85

        # 	noise_note 14, 13, 2, 86

        # 	noise_note 8, 13, 1, 102

        # 	sound_ret


