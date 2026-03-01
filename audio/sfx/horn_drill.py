class Z80_audio_sfx_horn_drill:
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
        # LABEL: SFX_Horn_Drill_Ch8
        # 	noise_note 3, 9, 2, 49

        # 	noise_note 3, 11, 2, 50

        # 	noise_note 3, 12, 2, 51

        # 	noise_note 8, 15, 1, 84

        # 	sound_ret


