class Z80_audio_sfx_cry22_1:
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
        # LABEL: SFX_Cry22_1_Ch5
        # 	duty_cycle_pattern 0, 1, 0, 1

        # 	square_note 2, 3, -5, 897

        # 	square_note 7, 15, 5, 1537

        # 	square_note 1, 12, 2, 1153

        # 	square_note 8, 9, 1, 897

        # 	sound_ret

        # 

        # LABEL: SFX_Cry22_1_Ch6
        # 	duty_cycle_pattern 3, 2, 3, 2

        # 	square_note 2, 3, -6, 1456

        # 	square_note 7, 13, 5, 1885

        # 	square_note 1, 11, 2, 1712

        # 	square_note 8, 6, 1, 1456

        # 	sound_ret

        # 

        # LABEL: SFX_Cry22_1_Ch8
        # 	noise_note 2, 9, 2, 73

        # 	noise_note 7, 11, 5, 41

        # 	noise_note 1, 10, 2, 57

        # 	noise_note 8, 9, 1, 73

        # 	sound_ret


