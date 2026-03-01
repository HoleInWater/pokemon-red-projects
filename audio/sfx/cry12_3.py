class Z80_audio_sfx_cry12_3:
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
        # LABEL: SFX_Cry12_3_Ch5
        # 	duty_cycle_pattern 2, 2, 1, 1

        # 	square_note 12, 15, 2, 1088

        # 	square_note 15, 14, 3, 1184

        # 	square_note 4, 13, 2, 1168

        # 	square_note 8, 13, 1, 1152

        # 	sound_ret

        # 

        # LABEL: SFX_Cry12_3_Ch6
        # 	duty_cycle_pattern 3, 2, 3, 2

        # 	square_note 11, 13, 2, 1080

        # 	square_note 14, 12, 6, 1176

        # 	square_note 3, 11, 2, 1160

        # 	square_note 8, 11, 1, 1144

        # 	sound_ret

        # 

        # LABEL: SFX_Cry12_3_Ch8
        # 	noise_note 10, 14, 6, 108

        # 	noise_note 15, 13, 2, 92

        # 	noise_note 3, 12, 2, 108

        # 	noise_note 8, 13, 1, 92

        # 	sound_ret


