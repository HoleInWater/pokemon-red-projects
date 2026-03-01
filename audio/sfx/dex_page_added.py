class Z80_audio_sfx_dex_page_added:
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
        # LABEL: SFX_Dex_Page_Added_Ch5
        # 	duty_cycle 2

        # 	pitch_sweep 4, 4

        # 	square_note 15, 15, 0, 1264

        # 	pitch_sweep 1, 7

        # 	square_note 15, 15, 2, 1616

        # 	pitch_sweep 0, 8

        # 	sound_ret

        # 

        # LABEL: SFX_Dex_Page_Added_Ch6
        # 	duty_cycle 2

        # 	square_note 15, 9, 2, 1536

        # 	square_note 15, 9, 2, 1922

        # 	sound_ret


