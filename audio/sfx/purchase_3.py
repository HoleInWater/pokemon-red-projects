class Z80_audio_sfx_purchase_3:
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
        # LABEL: SFX_Purchase_3_Ch5
        # 	duty_cycle 2

        # 	square_note 4, 14, 1, 1792

        # 	square_note 8, 15, 2, 2016

        # 	sound_ret

        # 

        # LABEL: SFX_Purchase_3_Ch6
        # 	duty_cycle 2

        # 	square_note 1, 0, 8, 0

        # 	square_note 4, 9, 1, 1729

        # 	square_note 8, 10, 2, 1953

        # 	sound_ret


