class Z80_audio_sfx_turn_on_pc_3:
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
        # LABEL: SFX_Turn_On_PC_3_Ch5
        # 	duty_cycle 2

        # 	square_note 15, 15, 2, 1984

        # 	square_note 15, 0, 0, 0

        # 	square_note 15, 0, 0, 0

        # 	square_note 3, 8, 1, 1920

        # 	square_note 3, 8, 1, 1792

        # 	square_note 3, 8, 1, 1856

        # 	square_note 3, 8, 1, 1792

        # 	square_note 3, 8, 1, 1920

        # 	square_note 3, 8, 1, 1792

        # 	square_note 3, 8, 1, 1984

        # 	square_note 3, 8, 1, 1792

        # 	sound_ret


