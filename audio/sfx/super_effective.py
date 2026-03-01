class Z80_audio_sfx_super_effective:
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
        # LABEL: SFX_Super_Effective_Ch8
        # 	noise_note 4, 15, 1, 52

        # 	noise_note 15, 15, 2, 100

        # 	sound_ret


