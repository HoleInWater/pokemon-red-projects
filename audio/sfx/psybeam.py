class Z80_audio_sfx_psybeam:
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
        # LABEL: SFX_Psybeam_Ch5
        # 	duty_cycle_pattern 2, 2, 0, 1

        # 	square_note 10, 15, 1, 1600

        # 	square_note 10, 15, 3, 1664

        # 	square_note 10, 15, 2, 1568

        # 	sound_loop 4, SFX_Psybeam_Ch5

        # 	square_note 10, 15, 1, 1600

        # 	sound_ret

        # 

        # LABEL: SFX_Psybeam_Ch6
        # 	duty_cycle_pattern 2, 3, 0, 3

        # 	square_note 10, 15, 3, 1393

        # 	square_note 7, 14, 3, 1329

        # 	square_note 10, 15, 1, 1361

        # 	sound_loop 4, SFX_Psybeam_Ch6

        # 	square_note 10, 15, 1, 1393

        # 	sound_ret

        # 

        # LABEL: SFX_Psybeam_Ch8
        # 	noise_note 2, 13, 1, 74

        # 	noise_note 2, 13, 2, 42

        # 	sound_loop 21, SFX_Psybeam_Ch8

        # 	sound_ret


