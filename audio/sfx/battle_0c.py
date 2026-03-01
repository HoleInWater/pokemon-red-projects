class Z80_audio_sfx_battle_0c:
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
        # LABEL: SFX_Battle_0C_Ch8
        # 	noise_note 15, 8, -7, 17

        # 	noise_note 4, 15, -7, 18

        # 	noise_note 10, 15, 1, 85

        # 	sound_ret


