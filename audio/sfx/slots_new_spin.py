class Z80_audio_sfx_slots_new_spin:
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
        # LABEL: SFX_Slots_New_Spin_Ch5
        # 	duty_cycle 3

        # 	square_note 5, 14, 1, 1792

        # 	square_note 2, 14, 1, 1920

        # 	square_note 15, 15, 1, 1984

        # 	sound_ret

        # 

        # LABEL: SFX_Slots_New_Spin_Ch6
        # 	duty_cycle 2

        # 	square_note 4, 12, 1, 1729

        # 	square_note 2, 12, 1, 1857

        # 	square_note 15, 13, 1, 1921

        # 	sound_ret


