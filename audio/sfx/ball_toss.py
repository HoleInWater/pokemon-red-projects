class Z80_audio_sfx_ball_toss:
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
        # LABEL: SFX_Ball_Toss_Ch5
        # 	duty_cycle 2

        # 	pitch_sweep 2, -7

        # 	square_note 15, 15, 2, 1920

        # 	sound_ret

        # 

        # LABEL: SFX_Ball_Toss_Ch6
        # 	duty_cycle 2

        # 	square_note 15, 12, 2, 1922

        # 	sound_ret


