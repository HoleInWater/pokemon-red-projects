class Z80_audio_sfx_withdraw_deposit_1:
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
        # LABEL: SFX_Withdraw_Deposit_1_Ch5
        # 	duty_cycle 1

        # 	pitch_sweep 3, -2

        # 	square_note 4, 15, 2, 1280

        # 	pitch_sweep 2, 2

        # 	square_note 4, 14, 2, 1280

        # 	pitch_sweep 3, -2

        # 	square_note 4, 15, 2, 1792

        # 	pitch_sweep 2, 2

        # 	square_note 15, 14, 2, 1792

        # 	pitch_sweep 0, 8

        # 	sound_ret


