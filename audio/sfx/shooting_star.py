class Z80_audio_sfx_shooting_star:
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
        # LABEL: SFX_Shooting_Star_Ch5
        # 	duty_cycle_pattern 3, 2, 1, 0

        # 	pitch_sweep 2, -7

        # 	square_note 4, 4, 0, 2016

        # 	square_note 4, 6, 0, 2016

        # 	square_note 4, 8, 0, 2016

        # 	square_note 8, 10, 0, 2016

        # 	square_note 8, 10, 0, 2016

        # 	square_note 8, 8, 0, 2016

        # 	square_note 8, 6, 0, 2016

        # 	square_note 8, 3, 0, 2016

        # 	square_note 15, 1, 2, 2016

        # 	pitch_sweep 0, 8

        # 	sound_ret


