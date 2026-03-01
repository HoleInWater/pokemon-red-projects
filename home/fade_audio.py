class Z80_home_fade_audio:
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
        # LABEL: FadeOutAudio:
        self.A = [wAudioFadeOutControl]
        self.A = self.A & self.A  #  currently fading out audio?
        # Jump to nz, .fadingOut
        self.A = [wStatusFlags2]
        # 	bit BIT_NO_AUDIO_FADE_OUT, a

        # 	ret nz

        self.A = 0x77
        # 	ldh [rAUDVOL], a

        return
        # .fadingOut

        self.A = [wAudioFadeOutCounter]
        self.A = self.A & self.A
        # Jump to z, .counterReachedZero
        self.A = (self.A - 1) & 0xFF
        # 	ld [wAudioFadeOutCounter], a

        return
        # .counterReachedZero

        self.A = [wAudioFadeOutCounterReloadValue]
        # 	ld [wAudioFadeOutCounter], a

        # 	ldh a, [rAUDVOL]

        self.A = self.A & self.A  #  has the volume reached 0?
        # Jump to z, .fadeOutComplete
        self.B = self.A
        self.A = self.A & $F
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.A = self.B
        self.A = self.A & $F0
        # 	swap a

        self.A = (self.A - 1) & 0xFF
        # 	swap a

        self.A = self.A | self.C
        # 	ldh [rAUDVOL], a

        return
        # .fadeOutComplete

        self.A = [wAudioFadeOutControl]
        self.B = self.A
        self.A = 0
        # 	ld [wAudioFadeOutControl], a

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.A = [wAudioSavedROMBank]
        # 	ld [wAudioROMBank], a

        self.A = self.B
        # 	ld [wNewSoundID], a

        # Jump to PlaySound

