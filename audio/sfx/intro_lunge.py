class Z80_audio_sfx_intro_lunge:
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
        # LABEL: SFX_Intro_Lunge_Ch8
        # 	noise_note 6, 2, 0, 16

        # 	noise_note 6, 2, -7, 64

        # 	noise_note 6, 4, -7, 65

        # 	noise_note 6, 8, -7, 65

        # 	noise_note 6, 12, -7, 66

        # 	noise_note 8, 13, 7, 66

        # 	noise_note 15, 14, 7, 67

        # 	noise_note 15, 15, 2, 67

        # 	sound_ret


