class Z80_audio_sfx_cry16_2:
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
        # LABEL: SFX_Cry16_2_Ch5
        # 	duty_cycle_pattern 3, 3, 0, 0

        # 	square_note 15, 13, 7, 1920

        # 	square_note 4, 14, 6, 1952

        # 	square_note 15, 13, 2, 1856

        # 	sound_ret

        # 

        # LABEL: SFX_Cry16_2_Ch6
        # 	duty_cycle_pattern 1, 1, 2, 2

        # 	square_note 15, 12, 7, 1875

        # 	square_note 5, 11, 6, 1906

        # 	square_note 15, 12, 2, 1809

        # 	sound_ret

        # 

        # LABEL: SFX_Cry16_2_Ch8
        # 	noise_note 13, 15, 6, 76

        # 	noise_note 4, 14, 6, 60

        # 	noise_note 15, 15, 2, 76

        # 	sound_ret


