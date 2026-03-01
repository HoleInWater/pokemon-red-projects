class Z80_home_audio:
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
        # LABEL: PlayDefaultMusic:
        # self.WaitForSoundToFinish()
        self.A = 0
        self.C = self.A
        self.D = self.A
        # 	ld [wLastMusicSoundID], a

        # Jump to PlayDefaultMusicCommon
        # 

        # LABEL: PlayDefaultMusicFadeOutCurrent:
        # ; Fade out the current music and then play the default music.

        self.C = 10
        self.D = 0
        self.A = [wStatusFlags4]
        # 	bit BIT_BATTLE_OVER_OR_BLACKOUT, a

        # Jump to z, PlayDefaultMusicCommon
        self.A = 0
        # 	ld [wLastMusicSoundID], a

        self.C = 8
        self.D = self.C
        # 

        # LABEL: PlayDefaultMusicCommon:
        self.A = [wWalkBikeSurfState]
        self.A = self.A & self.A
        # Jump to z, .walking
        # Compare A with $2
        # Jump to z, .surfing
        self.A = MUSIC_BIKE_RIDING
        # Jump to .next
        # 

        # .surfing

        self.A = MUSIC_SURFING
        # 

        # .next

        self.B = self.A
        self.A = self.D
        self.A = self.A & self.A  #  should current music be faded out first?
        self.A = BANK(Music_BikeRiding)
        # Jump to nz, .next2
        # 

        # ; Only change the audio ROM bank if the current music isn't going to be faded

        # ; out before the default music begins.

        # 	ld [wAudioROMBank], a

        # 

        # .next2

        # ; [wAudioSavedROMBank] will be copied to [wAudioROMBank] after fading out the

        # ; current music (if the current music is faded out).

        # 	ld [wAudioSavedROMBank], a

        # Jump to .next3
        # 

        # .walking

        self.A = [wMapMusicSoundID]
        self.B = self.A
        # self.CompareMapMusicBankWithCurrentBank()
        # Jump to c, .next4
        # 

        # .next3

        self.A = [wLastMusicSoundID]
        # Compare A with b  #  is the default music already playing?
        # 	ret z ; if so, do nothing

        # 

        # .next4

        self.A = self.C
        # 	ld [wAudioFadeOutControl], a

        self.A = self.B
        # 	ld [wLastMusicSoundID], a

        # 	ld [wNewSoundID], a

        # Jump to PlaySound
        # 

        # LABEL: UpdateMusic6Times:
        # ; This is called when entering a map, before fading out the current music and

        # ; playing the default music (i.e. the map's music or biking/surfing music).

        self.A = [wAudioROMBank]
        self.B = self.A
        # Compare A with BANK(Audio1_UpdateMusic)
        # Jump to nz, .checkForAudio2
        # ; audio 1

        self.HL = Audio1_UpdateMusic
        # Jump to .next
        # 

        # .checkForAudio2

        # Compare A with BANK(Audio2_UpdateMusic)
        # Jump to nz, .audio3
        # ; audio 2

        self.HL = Audio2_UpdateMusic
        # Jump to .next
        # 

        # .audio3

        self.HL = Audio3_UpdateMusic
        # 

        # .next

        self.C = 6
        # .loop

        # Stack operation: push bc
        # Stack operation: push hl
        # self.Bankswitch()
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: CompareMapMusicBankWithCurrentBank:
        # ; Compares the map music's audio ROM bank with the current audio ROM bank

        # ; and updates the audio ROM bank variables.

        # ; Returns whether the banks are different in carry.

        self.A = [wMapMusicROMBank]
        self.E = self.A
        self.A = [wAudioROMBank]
        # Compare A with e
        # Jump to nz, .differentBanks
        # 	ld [wAudioSavedROMBank], a

        self.A = self.A & self.A
        return
        # .differentBanks

        self.A = self.C  #  this is a fade-out counter value and it's always non-zero
        self.A = self.A & self.A
        self.A = self.E
        # Jump to nz, .next
        # ; If the fade-counter is non-zero, we don't change the audio ROM bank because

        # ; it's needed to keep playing the music as it fades out. The FadeOutAudio

        # ; routine will take care of copying [wAudioSavedROMBank] to [wAudioROMBank]

        # ; when the music has faded out.

        # 	ld [wAudioROMBank], a

        # .next

        # 	ld [wAudioSavedROMBank], a

        # 	scf

        return
        # 

        # LABEL: PlayMusic:
        self.B = self.A
        # 	ld [wNewSoundID], a

        self.A = 0
        # 	ld [wAudioFadeOutControl], a

        self.A = self.C
        # 	ld [wAudioROMBank], a

        # 	ld [wAudioSavedROMBank], a

        self.A = self.B
        # 

        # ; plays music specified by a. If value is $ff, music is stopped

        # LABEL: PlaySound:
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.B = self.A
        self.A = [wNewSoundID]
        self.A = self.A & self.A
        # Jump to z, .next
        self.A = 0
        # 	ld [wChannelSoundIDs + CHAN5], a

        # 	ld [wChannelSoundIDs + CHAN6], a

        # 	ld [wChannelSoundIDs + CHAN7], a

        # 	ld [wChannelSoundIDs + CHAN8], a

        # .next

        self.A = [wAudioFadeOutControl]
        self.A = self.A & self.A  #  has a fade-out length been specified?
        # Jump to z, .noFadeOut
        self.A = [wNewSoundID]
        self.A = self.A & self.A  #  is the new sound ID 0?
        # Jump to z, .done  #  if so, do nothing
        self.A = 0
        # 	ld [wNewSoundID], a

        self.A = [wLastMusicSoundID]
        # Compare A with $ff  #  has the music been stopped?
        # Jump to nz, .fadeOut  #  if not, fade out the current music
        # ; If it has been stopped, start playing the new music immediately.

        self.A = 0
        # 	ld [wAudioFadeOutControl], a

        # .noFadeOut

        self.A = 0
        # 	ld [wNewSoundID], a

        # 	ldh a, [hLoadedROMBank]

        # 	ldh [hSavedROMBank], a

        self.A = [wAudioROMBank]
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Compare A with BANK(Audio1_PlaySound)
        # Jump to nz, .checkForAudio2
        # ; audio 1

        self.A = self.B
        # self.Audio1_PlaySound()
        # Jump to .next2
        # 

        # .checkForAudio2

        # Compare A with BANK(Audio2_PlaySound)
        # Jump to nz, .audio3
        # ; audio 2

        self.A = self.B
        # self.Audio2_PlaySound()
        # Jump to .next2
        # 

        # .audio3

        self.A = self.B
        # self.Audio3_PlaySound()
        # 

        # .next2

        # 	ldh a, [hSavedROMBank]

        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Jump to .done
        # 

        # .fadeOut

        self.A = self.B
        # 	ld [wLastMusicSoundID], a

        self.A = [wAudioFadeOutControl]
        # 	ld [wAudioFadeOutCounterReloadValue], a

        # 	ld [wAudioFadeOutCounter], a

        self.A = self.B
        # 	ld [wAudioFadeOutControl], a

        # 

        # .done

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return

