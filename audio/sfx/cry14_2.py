class Z80_audio_sfx_cry14_2:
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
        # LABEL: SFX_Cry14_2_Ch5
        # 	duty_cycle_pattern 3, 3, 0, 0

        # 	square_note 8, 14, 4, 1936

        # 	square_note 15, 15, 5, 1984

        # 	square_note 8, 13, 1, 2008

        # 	sound_ret

        # 

        # LABEL: SFX_Cry14_2_Ch6
        # 	duty_cycle_pattern 2, 2, 1, 1

        # 	square_note 10, 12, 4, 1905

        # 	square_note 15, 11, 6, 1954

        # 	square_note 8, 10, 1, 1975

        # 	sound_ret

        # 

        # LABEL: SFX_Cry14_2_Ch8
        # 	noise_note 8, 14, 4, 76

        # 	noise_note 14, 12, 4, 60

        # 	noise_note 8, 13, 1, 44

        # 	sound_ret


