class Z80_audio_sfx_turn_off_pc_3:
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
        # LABEL: SFX_Turn_Off_PC_3_Ch5
        # 	duty_cycle 2

        # 	square_note 4, 15, 0, 1536

        # 	square_note 4, 15, 0, 1024

        # 	square_note 4, 15, 0, 512

        # 	square_note 1, 0, 0, 0

        # 	sound_ret


