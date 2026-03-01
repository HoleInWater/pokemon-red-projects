class Z80_audio_sfx_cry17_2:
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
        # LABEL: SFX_Cry17_2_Ch5
        # 	duty_cycle_pattern 0, 0, 3, 3

        # 	square_note 15, 15, 7, 1280

        # 	square_note 15, 14, 7, 1288

        # 	square_note 8, 11, 4, 1152

        # 	square_note 15, 10, 2, 1120

        # 	sound_ret

        # 

        # LABEL: SFX_Cry17_2_Ch6
        # 	duty_cycle_pattern 1, 0, 1, 0

        # 	square_note 14, 13, 7, 1153

        # 	square_note 14, 12, 7, 1161

        # 	square_note 10, 11, 4, 1025

        # 	square_note 15, 12, 2, 993

        # 	sound_ret

        # 

        # LABEL: SFX_Cry17_2_Ch8
        # 	noise_note 14, 15, 7, 124

        # 	noise_note 12, 15, 6, 108

        # 	noise_note 9, 14, 4, 124

        # 	noise_note 15, 14, 2, 108

        # 	sound_ret


