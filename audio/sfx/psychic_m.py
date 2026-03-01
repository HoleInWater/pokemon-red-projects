class Z80_audio_sfx_psychic_m:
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
        # LABEL: SFX_Psychic_M_Ch5
        # 	duty_cycle 2

        # 	pitch_sweep 15, 7

        # 	square_note 8, 12, 4, 1981

        # 	square_note 8, 12, 4, 1982

        # 	square_note 8, 12, 4, 1983

        # 	square_note 8, 12, 4, 1984

        # 	square_note 15, 12, 4, 1985

        # 	square_note 15, 15, 2, 1984

        # 	pitch_sweep 0, 8

        # 	sound_ret

        # 

        # LABEL: SFX_Psychic_M_Ch6
        # 	duty_cycle 2

        # 	square_note 8, 12, 4, 1904

        # 	square_note 8, 12, 4, 1889

        # 	square_note 8, 12, 4, 1890

        # 	square_note 8, 12, 4, 1891

        # 	square_note 15, 12, 4, 1892

        # 	square_note 15, 15, 2, 1892

        # 	sound_ret

        # 

        # LABEL: SFX_Psychic_M_Ch8
        # 	noise_note 15, 3, -7, 20

        # 	noise_note 15, 12, -7, 19

        # 	noise_note 15, 12, -7, 18

        # 	noise_note 15, 12, -7, 17

        # 	noise_note 15, 12, -7, 16

        # 	noise_note 15, 12, 2, 16

        # 	sound_ret


