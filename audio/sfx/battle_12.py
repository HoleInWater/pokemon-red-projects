class Z80_audio_sfx_battle_12:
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
        # LABEL: SFX_Battle_12_Ch8
        # 	noise_note 8, 4, -7, 35

        # 	noise_note 4, 12, 4, 34

        # 	noise_note 6, 15, 2, 35

        # 	sound_loop 4, SFX_Battle_12_Ch8

        # 	sound_ret


