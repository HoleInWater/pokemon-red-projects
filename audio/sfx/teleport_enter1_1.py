class Z80_audio_sfx_teleport_enter1_1:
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
        # LABEL: SFX_Teleport_Enter1_1_Ch5
        # 	duty_cycle 1

        # 	pitch_sweep 1, 7

        # 	square_note 15, 13, 7, 1792

        # 	square_note 15, 11, 7, 1664

        # 	square_note 15, 8, 7, 1536

        # 	square_note 15, 4, 7, 1408

        # 	square_note 15, 1, 7, 1280

        # 	pitch_sweep 0, 8

        # 	sound_ret


