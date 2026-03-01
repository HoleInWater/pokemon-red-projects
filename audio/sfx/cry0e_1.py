class Z80_audio_sfx_cry0e_1:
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
        # LABEL: SFX_Cry0E_1_Ch5
        # 	duty_cycle_pattern 2, 2, 1, 1

        # 	square_note 4, 14, 1, 1792

        # 	square_note 4, 15, 2, 1920

        # 	square_note 2, 9, 2, 1856

        # 	square_note 8, 14, 1, 1536

        # 	sound_ret

        # 

        # LABEL: SFX_Cry0E_1_Ch6
        # 	duty_cycle_pattern 0, 0, 2, 2

        # 	square_note 4, 11, 1, 1761

        # 	square_note 3, 12, 2, 1761

        # 	square_note 3, 6, 2, 1665

        # 	square_note 8, 11, 1, 1505

        # 	sound_ret

        # 

        # LABEL: SFX_Cry0E_1_Ch8
        # 	noise_note 2, 6, 1, 50

        # 	noise_note 2, 6, 1, 33

        # 	noise_note 8, 6, 1, 17

        # 	sound_ret


