class Z80_audio_sfx_cry15_3:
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
        # LABEL: SFX_Cry15_3_Ch5
        # 	duty_cycle_pattern 3, 3, 0, 0

        # 	square_note 4, 15, 3, 1920

        # 	square_note 15, 14, 7, 1792

        # 	square_note 8, 13, 3, 1808

        # 	square_note 4, 12, 2, 1792

        # 	square_note 4, 13, 2, 1776

        # 	square_note 8, 12, 1, 1760

        # 	sound_ret

        # 

        # LABEL: SFX_Cry15_3_Ch6
        # 	duty_cycle_pattern 1, 1, 2, 2

        # 	square_note 6, 12, 3, 1793

        # 	square_note 14, 11, 7, 1665

        # 	square_note 7, 11, 3, 1682

        # 	square_note 3, 10, 2, 1665

        # 	square_note 4, 11, 2, 1650

        # 	square_note 8, 10, 1, 1633

        # 	sound_ret

        # 

        # LABEL: SFX_Cry15_3_Ch8
        # 	noise_note 6, 14, 3, 92

        # 	noise_note 14, 13, 6, 76

        # 	noise_note 6, 12, 6, 60

        # 	noise_note 3, 11, 3, 76

        # 	noise_note 3, 10, 2, 92

        # 	noise_note 8, 11, 1, 108

        # 	sound_ret


