class Z80_audio_sfx_intro_whoosh:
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
        # LABEL: SFX_Intro_Whoosh_Ch8
        # 	noise_note 4, 2, -4, 32

        # 	noise_note 3, 10, 0, 32

        # 	noise_note 3, 11, 0, 33

        # 	noise_note 3, 12, 0, 34

        # 	noise_note 15, 13, 2, 36

        # 	sound_ret


