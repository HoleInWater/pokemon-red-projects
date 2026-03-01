class Z80_audio_sfx_battle_25:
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
        # LABEL: SFX_Battle_25_Ch8
        # 	noise_note 15, 4, -7, 65

        # 	noise_note 8, 8, -7, 65

        # 	noise_note 8, 12, -7, 65

        # 	noise_note 8, 15, 2, 66

        # 	noise_note 15, 15, 2, 65

        # 	sound_ret


