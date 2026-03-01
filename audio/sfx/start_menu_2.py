class Z80_audio_sfx_start_menu_2:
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
        # LABEL: SFX_Start_Menu_2_Ch8
        # 	noise_note 1, 14, 2, 51

        # 	noise_note 8, 14, 1, 34

        # 	sound_ret


