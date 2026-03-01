class Z80_audio_sfx_cry25_3:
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
        # LABEL: SFX_Cry25_3_Ch5
        # 	duty_cycle_pattern 2, 2, 1, 1

        # 	square_note 6, 15, 4, 1856

        # 	square_note 15, 14, 3, 1840

        # 	square_note 4, 15, 4, 1856

        # 	square_note 5, 11, 3, 1864

        # 	square_note 8, 13, 1, 1872

        # 	sound_ret

        # 

        # LABEL: SFX_Cry25_3_Ch6
        # 	duty_cycle_pattern 1, 3, 1, 3

        # 	square_note 6, 12, 3, 1810

        # 	square_note 15, 11, 3, 1796

        # 	square_note 3, 12, 3, 1810

        # 	square_note 4, 12, 3, 1825

        # 	square_note 8, 11, 1, 1842

        # 	sound_ret

        # 

        # LABEL: SFX_Cry25_3_Ch8
        # 	noise_note 8, 13, 6, 44

        # 	noise_note 12, 12, 6, 60

        # 	noise_note 10, 11, 6, 44

        # 	noise_note 8, 9, 1, 28

        # 	sound_ret


