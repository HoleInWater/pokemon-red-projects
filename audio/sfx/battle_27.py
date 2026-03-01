class Z80_audio_sfx_battle_27:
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
        # LABEL: SFX_Battle_27_Ch5
        # 	duty_cycle 2

        # 	square_note 15, 3, -7, 1984

        # LABEL: .loop1
        # 	square_note 15, 13, -7, 1984

        # 	sound_loop 4, .loop1

        # 	square_note 15, 13, 1, 1984

        # 	sound_ret

        # 

        # LABEL: SFX_Battle_27_Ch6
        # 	duty_cycle_pattern 2, 3, 0, 3

        # 	square_note 15, 2, -7, 1992

        # LABEL: .loop1
        # 	square_note 15, 12, -7, 1991

        # 	sound_loop 4, .loop1

        # 	square_note 15, 12, 1, 1992

        # 	sound_ret

        # 

        # LABEL: SFX_Battle_27_Ch8
        # 	noise_note 3, 9, 7, 18

        # 	noise_note 3, 10, 1, 17

        # 	sound_loop 10, SFX_Battle_27_Ch8

        # 	sound_ret


