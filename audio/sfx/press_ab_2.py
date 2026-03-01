class Z80_audio_sfx_press_ab_2:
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
        # LABEL: SFX_Press_AB_2_Ch5
        # 	duty_cycle 2

        # 	square_note 0, 9, 1, 1984

        # 	square_note 0, 8, 1, 2000

        # 	square_note 0, 9, 1, 1984

        # 	square_note 12, 10, 1, 2000

        # 	sound_ret


