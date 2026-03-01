class Z80_audio_sfx_healing_machine_1:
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
        # LABEL: SFX_Healing_Machine_1_Ch5
        # 	duty_cycle 2

        # 	pitch_sweep 2, -4

        # 	square_note 4, 15, 2, 1280

        # 	pitch_sweep 2, 2

        # 	square_note 2, 15, 1, 1280

        # 	pitch_sweep 0, 8

        # 	square_note 1, 0, 0, 0

        # 	sound_ret


