class Z80_audio_sfx_cry1a_1:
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
        # LABEL: SFX_Cry1A_1_Ch5
        # 	duty_cycle_pattern 3, 3, 0, 0

        # 	square_note 6, 15, 7, 1856

        # 	square_note 12, 14, 6, 1860

        # 	square_note 6, 13, 5, 1872

        # 	square_note 4, 12, 3, 1888

        # 	square_note 3, 12, 3, 1920

        # 	square_note 8, 13, 1, 1952

        # 	sound_ret

        # 

        # LABEL: SFX_Cry1A_1_Ch6
        # 	duty_cycle_pattern 0, 0, 2, 2

        # 	square_note 6, 12, 7, 1793

        # 	square_note 11, 11, 6, 1794

        # 	square_note 6, 10, 5, 1809

        # 	square_note 4, 9, 3, 1825

        # 	square_note 3, 10, 3, 1857

        # 	square_note 8, 9, 1, 1890

        # 	sound_ret

        # 

        # LABEL: SFX_Cry1A_1_Ch8
        # 	noise_note 3, 14, 2, 60

        # 	noise_note 8, 13, 6, 76

        # 	noise_note 5, 13, 4, 60

        # 	noise_note 12, 12, 7, 76

        # 	noise_note 2, 14, 2, 60

        # 	noise_note 8, 13, 1, 44

        # 	sound_ret


