class Z80_audio_sfx_faint_thud:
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
        # LABEL: SFX_Faint_Thud_Ch5
        # 	square_note 15, 13, 1, 512

        # 	pitch_sweep 0, 8

        # 	sound_ret

        # 

        # LABEL: SFX_Faint_Thud_Ch8
        # 	noise_note 4, 15, 5, 51

        # 	noise_note 8, 15, 4, 34

        # 	noise_note 15, 15, 2, 33

        # 	sound_ret


