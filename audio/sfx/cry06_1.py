class Z80_audio_sfx_cry06_1:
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
        # LABEL: SFX_Cry06_1_Ch5
        # 	duty_cycle_pattern 3, 3, 2, 2

        # 	square_note 6, 8, 3, 583

        # 	square_note 15, 6, 2, 550

        # 	square_note 4, 5, 2, 581

        # 	square_note 9, 6, 3, 518

        # 	square_note 15, 8, 2, 549

        # 	square_note 15, 4, 2, 519

        # 

        # LABEL: SFX_Cry06_1_Ch6
        # 	sound_ret

        # 

        # LABEL: SFX_Cry06_1_Ch8
        # 	noise_note 8, 13, 4, 140

        # 	noise_note 4, 14, 2, 156

        # 	noise_note 15, 12, 6, 140

        # 	noise_note 8, 14, 4, 172

        # 	noise_note 15, 13, 7, 156

        # 	noise_note 15, 15, 2, 172

        # 	sound_ret


