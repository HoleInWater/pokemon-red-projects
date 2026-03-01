class Z80_audio_sfx_cry19_3:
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
        # LABEL: SFX_Cry19_3_Ch5
        # 	duty_cycle_pattern 0, 1, 2, 3

        # 	square_note 7, 13, 2, 1856

        # 	square_note 15, 14, 5, 1888

        # 	square_note 15, 12, 1, 1840

        # 	sound_ret

        # 

        # LABEL: SFX_Cry19_3_Ch6
        # 	duty_cycle_pattern 2, 0, 0, 1

        # 	square_note 2, 12, 2, 1793

        # 	square_note 4, 12, 2, 1800

        # 	square_note 15, 13, 7, 1857

        # 	square_note 15, 10, 2, 1793

        # 

        # LABEL: SFX_Cry19_3_Ch8
        # 	sound_ret


