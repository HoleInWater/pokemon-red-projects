class Z80_audio_sfx_cry05_3:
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
        # LABEL: SFX_Cry05_3_Ch5
        # 	duty_cycle_pattern 0, 0, 2, 2

        # 	square_note 6, 14, 2, 1280

        # 	square_note 6, 14, 3, 1408

        # 	square_note 6, 13, 3, 1392

        # 	square_note 8, 10, 1, 1376

        # 	sound_ret

        # 

        # LABEL: SFX_Cry05_3_Ch6
        # 	duty_cycle_pattern 3, 3, 1, 1

        # 	square_note 6, 14, 2, 1154

        # 	square_note 6, 13, 3, 1281

        # 	square_note 6, 11, 2, 1250

        # 	square_note 8, 8, 1, 1217

        # 

        # LABEL: SFX_Cry05_3_Ch8
        # 	sound_ret


