class Z80_audio_sfx_cry0b_3:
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
        # LABEL: SFX_Cry0B_3_Ch5
        # 	duty_cycle_pattern 3, 0, 3, 0

        # 	square_note 4, 15, 1, 1792

        # 	square_note 4, 14, 1, 1920

        # 	square_note 4, 13, 1, 1856

        # 	square_note 4, 14, 1, 1856

        # 	square_note 4, 15, 1, 1920

        # 	square_note 4, 13, 1, 1792

        # 	square_note 4, 15, 1, 1793

        # 	square_note 4, 13, 1, 1922

        # 	square_note 4, 12, 1, 1858

        # 	square_note 8, 11, 1, 1857

        # 	sound_ret

        # 

        # LABEL: SFX_Cry0B_3_Ch6
        # 	duty_cycle_pattern 1, 0, 1, 0

        # 	square_note 12, 0, 8, 0

        # 	square_note 4, 15, 1, 1793

        # 	square_note 4, 14, 1, 1922

        # 	square_note 4, 13, 1, 1857

        # 	square_note 4, 14, 1, 1857

        # 	square_note 4, 15, 1, 1922

        # 	square_note 8, 13, 1, 1793

        # 	sound_ret

        # 

        # LABEL: SFX_Cry0B_3_Ch8
        # 	noise_note 15, 0, 8, 0

        # 	noise_note 4, 0, 8, 0

        # 	noise_note 4, 13, 1, 76

        # 	noise_note 4, 11, 1, 44

        # 	noise_note 4, 13, 1, 60

        # 	noise_note 4, 11, 1, 60

        # 	noise_note 4, 12, 1, 44

        # 	noise_note 8, 10, 1, 76

        # 	sound_ret


