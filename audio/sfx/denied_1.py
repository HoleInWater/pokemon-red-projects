class Z80_audio_sfx_denied_1:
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
        # LABEL: SFX_Denied_1_Ch5
        # 	duty_cycle 3

        # 	pitch_sweep 5, -2

        # 	square_note 4, 15, 0, 1280

        # 	pitch_sweep 0, 8

        # 	square_note 4, 0, 0, 0

        # 	square_note 15, 15, 0, 1280

        # 	square_note 1, 0, 0, 0

        # 	sound_ret

        # 

        # LABEL: SFX_Denied_1_Ch6
        # 	duty_cycle 3

        # 	square_note 4, 15, 0, 1025

        # 	square_note 4, 0, 0, 0

        # 	square_note 15, 15, 0, 1025

        # 	square_note 1, 0, 0, 0

        # 	sound_ret


