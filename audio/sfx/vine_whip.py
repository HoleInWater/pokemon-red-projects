class Z80_audio_sfx_vine_whip:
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
        # LABEL: SFX_Vine_Whip_Ch8
        # 	noise_note 1, 12, 2, 51

        # 	noise_note 2, 15, 2, 33

        # 	noise_note 1, 14, 2, 51

        # 	noise_note 1, 12, 2, 50

        # 	noise_note 1, 9, 2, 18

        # 	noise_note 1, 11, 2, 49

        # 	noise_note 12, 9, 1, 16

        # 	noise_note 8, 15, 2, 65

        # 	sound_ret


