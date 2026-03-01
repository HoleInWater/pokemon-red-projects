class Z80_audio_sfx_slots_stop_wheel:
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
        # LABEL: SFX_Slots_Stop_Wheel_Ch5
        # 	duty_cycle 2

        # 	square_note 1, 15, 2, 1696

        # 	square_note 1, 15, 2, 1760

        # 	square_note 8, 15, 1, 1792

        # 	sound_ret


