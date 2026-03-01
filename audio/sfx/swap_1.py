class Z80_audio_sfx_swap_1:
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
        # LABEL: SFX_Swap_1_Ch5
        # 	duty_cycle 2

        # 	square_note 8, 14, 1, 1856

        # 	sound_ret

        # 

        # LABEL: SFX_Swap_1_Ch6
        # 	duty_cycle 2

        # 	square_note 2, 0, 8, 0

        # 	square_note 8, 11, 1, 1857

        # 	sound_ret


