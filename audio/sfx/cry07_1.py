class Z80_audio_sfx_cry07_1:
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
        # LABEL: SFX_Cry07_1_Ch5
        # 	duty_cycle_pattern 3, 3, 0, 0

        # 	square_note 4, 15, 3, 1760

        # 	square_note 15, 14, 4, 1600

        # 	square_note 8, 12, 1, 1568

        # 	sound_ret

        # 

        # LABEL: SFX_Cry07_1_Ch6
        # 	duty_cycle_pattern 0, 0, 2, 2

        # 	square_note 3, 12, 3, 1667

        # 	square_note 14, 11, 4, 1538

        # 	square_note 8, 10, 1, 1537

        # 	sound_ret

        # 

        # LABEL: SFX_Cry07_1_Ch8
        # 	noise_note 4, 13, 3, 92

        # 	noise_note 15, 14, 6, 76

        # 	noise_note 8, 11, 1, 92

        # 	sound_ret


