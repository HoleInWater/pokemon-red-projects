class Z80_audio_sfx_cry0a_3:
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
        # LABEL: SFX_Cry0A_3_Ch5
        # 	duty_cycle_pattern 3, 3, 0, 0

        # 	square_note 8, 15, 7, 1760

        # 	square_note 6, 14, 6, 1765

        # 	square_note 3, 15, 4, 1760

        # 	square_note 3, 15, 6, 1744

        # 	square_note 3, 14, 3, 1728

        # 	square_note 4, 15, 2, 1712

        # 	square_note 15, 10, 2, 1736

        # 	sound_ret

        # 

        # LABEL: SFX_Cry0A_3_Ch6
        # 	duty_cycle_pattern 0, 0, 1, 1

        # 	square_note 3, 0, 8, 0

        # 	square_note 8, 10, 7, 1697

        # 	square_note 6, 8, 6, 1699

        # 	square_note 3, 7, 4, 1697

        # 	square_note 3, 7, 6, 1681

        # 	square_note 3, 8, 3, 1666

        # 	square_note 4, 10, 2, 1649

        # 	square_note 15, 7, 2, 1673

        # 	sound_ret

        # 

        # LABEL: SFX_Cry0A_3_Ch8
        # 	noise_note 2, 15, 2, 60

        # 	noise_note 8, 14, 4, 62

        # 	noise_note 8, 13, 7, 60

        # 	noise_note 5, 12, 5, 59

        # 	noise_note 3, 13, 4, 44

        # 	noise_note 2, 11, 6, 60

        # 	noise_note 3, 10, 4, 44

        # 	noise_note 8, 9, 1, 60

        # 	sound_ret


