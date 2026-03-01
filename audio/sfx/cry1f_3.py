class Z80_audio_sfx_cry1f_3:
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
        # LABEL: SFX_Cry1F_3_Ch5
        # 	duty_cycle_pattern 2, 2, 1, 1

        # 	square_note 3, 15, 4, 1601

        # 	square_note 13, 13, 6, 1825

        # 	square_note 8, 15, 4, 1817

        # 	square_note 8, 12, 1, 1818

        # 	sound_ret

        # 

        # LABEL: SFX_Cry1F_3_Ch6
        # 	duty_cycle_pattern 3, 0, 3, 0

        # 	square_note 4, 15, 4, 1408

        # 	square_note 14, 14, 6, 1760

        # 	square_note 8, 13, 5, 1752

        # 	square_note 8, 13, 1, 1756

        # 	sound_ret

        # 

        # LABEL: SFX_Cry1F_3_Ch8
        # 	noise_note 5, 12, 4, 70

        # 	noise_note 13, 10, 5, 68

        # 	noise_note 8, 12, 4, 69

        # 	noise_note 8, 11, 1, 68

        # 	sound_ret


