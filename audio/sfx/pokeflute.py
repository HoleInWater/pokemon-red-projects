class Z80_audio_sfx_pokeflute:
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
        # LABEL: SFX_Pokeflute_Ch3
        # 	vibrato 16, 1, 4

        # 	note_type 12, 1, 0

        # 	octave 5

        # 	note E_, 2

        # 	note F_, 2

        # 	note G_, 4

        # 	note A_, 2

        # 	note G_, 2

        # 	octave 6

        # 	note C_, 4

        # 	note C_, 2

        # 	note D_, 2

        # 	note C_, 2

        # 	octave 5

        # 	note G_, 2

        # 	note A_, 2

        # 	note F_, 2

        # 	note G_, 8

        # 	rest 12

        # 	sound_ret


