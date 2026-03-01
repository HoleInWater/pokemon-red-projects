class Z80_audio_sfx_cry00_3:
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
        # LABEL: SFX_Cry00_3_Ch5
        # 	duty_cycle_pattern 3, 3, 1, 1

        # 	square_note 4, 15, 3, 1816

        # 	square_note 15, 14, 5, 1944

        # 	square_note 8, 9, 1, 1880

        # 	sound_ret

        # 

        # LABEL: SFX_Cry00_3_Ch6
        # 	duty_cycle_pattern 2, 2, 0, 0

        # 	square_note 5, 11, 3, 1800

        # 	square_note 15, 12, 5, 1928

        # 	square_note 8, 7, 1, 1864

        # 	sound_ret

        # 

        # LABEL: SFX_Cry00_3_Ch8
        # 	noise_note 3, 10, 1, 28

        # 	noise_note 14, 9, 4, 44

        # 	noise_note 8, 8, 1, 28

        # 	sound_ret


