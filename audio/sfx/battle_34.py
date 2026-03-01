class Z80_audio_sfx_battle_34:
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
        # LABEL: SFX_Battle_34_Ch5
        # 	duty_cycle_pattern 3, 2, 3, 1

        # 	square_note 8, 15, -7, 1016

        # 	square_note 15, 15, -7, 1024

        # 	square_note 15, 15, 3, 1024

        # 	sound_ret

        # 

        # LABEL: SFX_Battle_34_Ch6
        # 	duty_cycle_pattern 2, 3, 1, 0

        # 	square_note 8, 14, -7, 960

        # 	square_note 15, 14, -7, 960

        # 	square_note 15, 14, 3, 960

        # 	sound_ret

        # 

        # LABEL: SFX_Battle_34_Ch8
        # 	noise_note 4, 15, -7, 81

        # 	noise_note 8, 15, -7, 84

        # 	noise_note 15, 15, -7, 85

        # 	noise_note 15, 15, 3, 86

        # 	sound_ret


