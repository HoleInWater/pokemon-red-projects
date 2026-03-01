class Z80_audio_sfx_go_outside_1:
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
        # LABEL: SFX_Go_Outside_1_Ch8
        # 	noise_note 2, 15, 1, 84

        # 	noise_note 12, 7, 1, 35

        # 	noise_note 2, 11, 1, 84

        # 	noise_note 12, 6, 1, 35

        # 	noise_note 6, 4, 1, 84

        # 	sound_ret


