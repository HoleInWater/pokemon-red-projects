class Z80_audio_sfx_ball_poof:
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
        # LABEL: SFX_Ball_Poof_Ch5
        # 	duty_cycle 2

        # 	pitch_sweep 1, 6

        # 	square_note 15, 15, 2, 1024

        # 	pitch_sweep 0, 8

        # 	sound_ret

        # 

        # LABEL: SFX_Ball_Poof_Ch8
        # 	noise_note 15, 10, 2, 34

        # 	sound_ret


