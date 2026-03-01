class Z80_audio_sfx_cry04_1:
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
        # LABEL: SFX_Cry04_1_Ch5
        # 	duty_cycle_pattern 3, 3, 0, 0

        # 	square_note 4, 15, 7, 1696

        # 	square_note 8, 14, 6, 1700

        # 	square_note 4, 13, 6, 1696

        # 	square_note 12, 13, 3, 1568

        # 	square_note 8, 12, 3, 1572

        # 	square_note 4, 12, 2, 1568

        # 	square_note 8, 11, 1, 1552

        # 	sound_ret

        # 

        # LABEL: SFX_Cry04_1_Ch6
        # 	duty_cycle_pattern 1, 1, 2, 2

        # 	square_note 4, 14, 7, 1537

        # 	square_note 8, 13, 6, 1539

        # 	square_note 4, 12, 6, 1537

        # 	square_note 12, 12, 3, 1409

        # 	square_note 8, 11, 3, 1411

        # 	square_note 4, 11, 2, 1410

        # 	square_note 8, 10, 1, 1393

        # 	sound_ret

        # 

        # LABEL: SFX_Cry04_1_Ch8
        # 	noise_note 7, 13, 6, 92

        # 	noise_note 8, 14, 6, 76

        # 	noise_note 4, 13, 4, 92

        # 	noise_note 4, 13, 4, 76

        # 	noise_note 7, 12, 3, 76

        # 	noise_note 8, 10, 1, 92

        # 	sound_ret


