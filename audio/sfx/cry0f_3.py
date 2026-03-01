class Z80_audio_sfx_cry0f_3:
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
        # LABEL: SFX_Cry0F_3_Ch5
        # 	duty_cycle_pattern 3, 3, 0, 1

        # 	square_note 4, 15, 7, 1984

        # 	square_note 12, 14, 6, 1986

        # 	square_note 6, 11, 5, 1664

        # 	square_note 4, 12, 4, 1648

        # 	square_note 4, 11, 5, 1632

        # 	square_note 8, 12, 1, 1600

        # 	sound_ret

        # 

        # LABEL: SFX_Cry0F_3_Ch6
        # 	duty_cycle_pattern 3, 0, 3, 0

        # 	square_note 3, 12, 7, 1921

        # 	square_note 12, 11, 6, 1920

        # 	square_note 6, 10, 5, 1601

        # 	square_note 4, 12, 4, 1586

        # 	square_note 6, 11, 5, 1569

        # 	square_note 8, 10, 1, 1538

        # 	sound_ret

        # 

        # LABEL: SFX_Cry0F_3_Ch8
        # 	noise_note 3, 14, 4, 60

        # 	noise_note 12, 13, 6, 44

        # 	noise_note 4, 14, 4, 60

        # 	noise_note 8, 11, 7, 92

        # 	noise_note 15, 12, 2, 93

        # 	sound_ret


