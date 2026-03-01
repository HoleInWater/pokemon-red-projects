class Z80_audio_sfx_noise_instrument16_1:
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
        # LABEL: SFX_Noise_Instrument16_1_Ch8
        # 	noise_note 2, 9, 1, 40

        # 	noise_note 0, 7, 1, 24

        # 	sound_ret


