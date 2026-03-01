class Z80_audio_sfx_battle_32:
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
        # LABEL: SFX_Battle_32_Ch5
        # 	duty_cycle 2

        # 	pitch_sweep 10, -7

        # 	square_note 8, 15, 1, 1792

        # 	pitch_sweep 0, 8

        # 	sound_ret

        # 

        # LABEL: SFX_Battle_32_Ch6
        # 	duty_cycle 3

        # 	square_note 8, 15, 1, 1793

        # 	sound_ret


