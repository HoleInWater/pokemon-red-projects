class Z80_audio_sfx_cry02_2:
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
        # LABEL: SFX_Cry02_2_Ch5
        # 	duty_cycle 0

        # 	square_note 8, 15, 5, 1152

        # 	square_note 2, 14, 1, 1504

        # 	square_note 8, 13, 1, 1500

        # 	sound_ret

        # 

        # LABEL: SFX_Cry02_2_Ch6
        # 	duty_cycle_pattern 2, 2, 1, 1

        # 	square_note 7, 9, 5, 1089

        # 	square_note 2, 8, 1, 1313

        # 	square_note 8, 6, 1, 1306

        # 

        # LABEL: SFX_Cry02_2_Ch8
        # 	sound_ret


