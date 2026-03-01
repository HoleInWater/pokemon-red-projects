class Z80_audio_poke_flute:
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
        # LABEL: Music_PokeFluteInBattle:
        # 	; begin playing the "caught mon" sound effect

        self.A = SFX_CAUGHT_MON
        # self.PlaySoundWaitForCurrent()
        # 	; then immediately overwrite the channel pointers

        self.HL = wChannelCommandPointers + CHAN5 * 2
        self.DE = SFX_Pokeflute_Ch5
        # self.Audio2_OverwriteChannelPointer()
        self.DE = SFX_Pokeflute_Ch6
        # self.Audio2_OverwriteChannelPointer()
        self.DE = SFX_Pokeflute_Ch7
        # 

        # LABEL: Audio2_OverwriteChannelPointer
        self.A = self.E
        # 	ld [hli], a

        self.A = self.D
        # 	ld [hli], a

        return

