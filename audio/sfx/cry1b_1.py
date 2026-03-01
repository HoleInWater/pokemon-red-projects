class Z80_audio_sfx_cry1b_1:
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
        # LABEL: SFX_Cry1B_1_Ch5
        # 	duty_cycle_pattern 3, 3, 0, 0

        # 	square_note 6, 15, 7, 1728

        # 	square_note 15, 14, 7, 1792

        # 	square_note 4, 15, 4, 1776

        # 	square_note 4, 14, 4, 1760

        # 	square_note 8, 13, 1, 1744

        # 	sound_ret

        # 

        # LABEL: SFX_Cry1B_1_Ch6
        # 	duty_cycle_pattern 0, 0, 2, 2

        # 	square_note 7, 14, 6, 1665

        # 	square_note 14, 13, 5, 1729

        # 	square_note 4, 12, 4, 1713

        # 	square_note 4, 13, 4, 1697

        # 	square_note 8, 12, 1, 1681

        # 	sound_ret

        # 

        # LABEL: SFX_Cry1B_1_Ch8
        # 	noise_note 10, 10, 6, 60

        # 	noise_note 14, 9, 4, 44

        # 	noise_note 5, 10, 3, 60

        # 	noise_note 8, 9, 1, 44

        # 	sound_ret


