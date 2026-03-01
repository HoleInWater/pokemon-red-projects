class Z80_audio_sfx_run:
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
        # LABEL: SFX_Run_Ch8
        # 	noise_note 2, 6, 1, 35

        # 	noise_note 2, 10, 1, 51

        # 	noise_note 2, 12, 1, 51

        # 	noise_note 2, 5, 1, 17

        # 	noise_note 2, 15, 1, 51

        # 	noise_note 2, 4, 1, 17

        # 	noise_note 2, 12, 1, 51

        # 	noise_note 2, 3, 1, 17

        # 	noise_note 2, 8, 1, 51

        # 	noise_note 2, 3, 1, 17

        # 	noise_note 8, 4, 1, 51

        # 	sound_ret


