class Z80_audio_sfx_cut_3:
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
        # LABEL: SFX_Cut_3_Ch8
        # 	noise_note 2, 15, 7, 36

        # 	noise_note 2, 15, 7, 52

        # 	noise_note 4, 15, 7, 68

        # 	noise_note 8, 15, 4, 85

        # 	noise_note 8, 15, 1, 68

        # 	sound_ret


