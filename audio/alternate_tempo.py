class Z80_audio_alternate_tempo:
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
        # ; an alternate start for MeetRival which has a different first measure

        # LABEL: Music_RivalAlternateStart:
        self.C = BANK(Music_MeetRival)
        self.A = MUSIC_MEET_RIVAL
        # self.PlayMusic()
        self.HL = wChannelCommandPointers
        self.DE = Music_MeetRival_Ch1_AlternateStart
        # self.Audio1_OverwriteChannelPointer()
        self.DE = Music_MeetRival_Ch2_AlternateStart
        # self.Audio1_OverwriteChannelPointer()
        self.DE = Music_MeetRival_Ch3_AlternateStart
        # 

        # LABEL: Audio1_OverwriteChannelPointer
        self.A = self.E
        # 	ld [hli], a

        self.A = self.D
        # 	ld [hli], a

        return
        # 

        # ; an alternate tempo for MeetRival which is slightly slower

        # LABEL: Music_RivalAlternateTempo:
        self.C = BANK(Music_MeetRival)
        self.A = MUSIC_MEET_RIVAL
        # self.PlayMusic()
        self.HL = wChannelCommandPointers
        self.DE = Music_MeetRival_Ch1_AlternateTempo
        # Jump to Audio1_OverwriteChannelPointer
        # 

        # ; applies both the alternate start and alternate tempo

        # LABEL: Music_RivalAlternateStartAndTempo:
        # self.Music_RivalAlternateStart()
        self.HL = wChannelCommandPointers
        self.DE = Music_MeetRival_Ch1_AlternateStartAndTempo
        # Jump to Audio1_OverwriteChannelPointer
        # 

        # ; an alternate tempo for Cities1 which is used for the Hall of Fame room

        # LABEL: Music_Cities1AlternateTempo:
        self.A = 10
        # 	ld [wAudioFadeOutCounterReloadValue], a

        # 	ld [wAudioFadeOutCounter], a

        self.A = 0xff  #  stop playing music after the fade-out is finished
        # 	ld [wAudioFadeOutControl], a

        self.C = 100
        # self.DelayFrames()  #  wait for the fade-out to finish
        self.C = BANK(Music_Cities1)
        self.A = MUSIC_CITIES1
        # self.PlayMusic()
        self.HL = wChannelCommandPointers
        self.DE = Music_Cities1_Ch1_AlternateTempo
        # Jump to Audio1_OverwriteChannelPointer

