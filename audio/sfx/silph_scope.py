class Z80_audio_sfx_silph_scope:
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
        # LABEL: SFX_Silph_Scope_Ch5
        # 	duty_cycle 0

        # 	square_note 0, 13, 2, 1792

        # 	square_note 0, 13, 2, 1856

        # 	square_note 0, 13, 2, 1920

        # 	square_note 0, 13, 2, 1984

        # 	square_note 10, 14, 1, 2016

        # 	square_note 1, 0, 0, 0

        # 	sound_ret


