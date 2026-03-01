class Z80_audio_sfx_cry21_1:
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
        # LABEL: SFX_Cry21_1_Ch5
        # 	duty_cycle_pattern 0, 1, 2, 3

        # 	square_note 3, 15, 3, 1380

        # 	square_note 2, 14, 2, 1348

        # 	square_note 5, 13, 1, 1314

        # 	square_note 2, 11, 2, 1156

        # 	square_note 8, 13, 1, 1186

        # 	square_note 3, 15, 3, 1316

        # 	square_note 4, 14, 4, 1252

        # 	square_note 8, 13, 1, 1282

        # 	sound_ret

        # 

        # LABEL: SFX_Cry21_1_Ch6
        # 	duty_cycle_pattern 3, 0, 3, 0

        # 	square_note 3, 13, 3, 1376

        # 	square_note 2, 12, 2, 1344

        # 	square_note 5, 12, 1, 1312

        # 	square_note 2, 9, 2, 1152

        # 	square_note 8, 12, 1, 1184

        # 	square_note 3, 13, 3, 1312

        # 	square_note 3, 12, 4, 1248

        # 	square_note 8, 12, 1, 1280

        # 

        # LABEL: SFX_Cry21_1_Ch8
        # 	sound_ret


