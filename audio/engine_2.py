class Z80_audio_engine_2:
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
        # ; The second of three duplicated sound engines.

        # ; This copy has a few differences relating to battle sound effects

        # ; and the low health alarm that plays in battle

        # 

        # LABEL: Audio2_UpdateMusic:
        self.C = CHAN1
        # .loop

        self.B = 0
        self.HL = wChannelSoundIDs
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .nextChannel
        self.A = self.C
        # Compare A with CHAN5
        # Jump to nc, .applyAffects  #  if sfx channel
        self.A = [wMuteAudioAndPauseMusic]
        self.A = self.A & self.A
        # Jump to z, .applyAffects
        # 	bit BIT_MUTE_AUDIO, a

        # Jump to nz, .nextChannel
        # 	set BIT_MUTE_AUDIO, a

        # 	ld [wMuteAudioAndPauseMusic], a

        self.A = 0  #  disable all channels' output
        # 	ldh [rAUDTERM], a

        # 	ldh [rAUD3ENA], a

        self.A = AUD3ENA_ON
        # 	ldh [rAUD3ENA], a

        # Jump to .nextChannel
        # .applyAffects

        # self.Audio2_ApplyMusicAffects()
        # .nextChannel

        self.A = self.C
        self.C = (self.C + 1) & 0xFF  #  inc channel number
        # Compare A with CHAN8
        # Jump to nz, .loop
        return
        # 

        # ; this routine checks flags for music effects currently applied

        # ; to the channel and calls certain functions based on flags.

        # LABEL: Audio2_ApplyMusicAffects
        self.B = 0x0
        self.HL = wChannelNoteDelayCounters  #  delay until next note
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Compare A with 1  #  if the delay is 1, play next note
        # Jump to z, Audio2_PlayNextNote
        self.A = (self.A - 1) & 0xFF  #  otherwise, decrease the delay timer
        # 	ld [hl], a

        self.A = self.C
        # Compare A with CHAN5
        # Jump to nc, .startChecks  #  if a sfx channel
        self.HL = wChannelSoundIDs + CHAN5
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .startChecks
        return
        # .startChecks

        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_ROTATE_DUTY_CYCLE, [hl]

        # Jump to z, .checkForExecuteMusic
        # self.Audio2_ApplyDutyCyclePattern()
        # .checkForExecuteMusic

        self.B = 0
        self.HL = wChannelFlags2
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_EXECUTE_MUSIC, [hl]

        # Jump to nz, .checkForPitchSlide
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_NOISE_OR_SFX, [hl]

        # Jump to nz, .skipPitchSlideVibrato
        # .checkForPitchSlide

        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_PITCH_SLIDE_ON, [hl]

        # Jump to z, .checkVibratoDelay
        # Jump to Audio2_ApplyPitchSlide
        # .checkVibratoDelay

        self.HL = wChannelVibratoDelayCounters
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & self.A  #  check if delay is over
        # Jump to z, .checkForVibrato
        # 	dec [hl] ; otherwise, dec delay

        # .skipPitchSlideVibrato

        return
        # .checkForVibrato

        self.HL = wChannelVibratoExtents
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to nz, .vibrato
        return  #  no vibrato
        # .vibrato

        self.D = self.A
        self.HL = wChannelVibratoRates
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & $F
        self.A = self.A & self.A
        # Jump to z, .applyVibrato
        # 	dec [hl] ; decrement counter

        return
        # .applyVibrato

        self.A = [hl]
        # 	swap [hl]

        self.A = self.A | [HL]
        # 	ld [hl], a ; reload the counter

        self.HL = wChannelFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        self.E = [hl]  #  get note pitch
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # ; This is the only code that sets/resets the vibrato direction bit, so it

        # ; continuously alternates which path it takes.

        # 	bit BIT_VIBRATO_DIRECTION, [hl]

        # Jump to z, .unset
        # 	res BIT_VIBRATO_DIRECTION, [hl]

        self.A = self.D
        self.A = self.A & $F
        self.D = self.A
        self.A = self.E
        self.A = (self.A - self.D) & 0xFF
        # Jump to nc, .noCarry
        self.A = 0
        # .noCarry

        # Jump to .done
        # .unset

        # 	set BIT_VIBRATO_DIRECTION, [hl]

        self.A = self.D
        self.A = self.A & $F0
        # 	swap a

        # 	add e

        # Jump to nc, .done
        self.A = 0xff
        # .done

        self.D = self.A
        self.B = REG_FREQUENCY_LO
        # self.Audio2_GetRegisterPointer()
        # 	ld [hl], d

        return
        # 

        # ; this routine executes all music commands that take up no time,

        # ; like tempo changes, duty cycle changes etc. and doesn't return

        # ; until the first note is reached

        # LABEL: Audio2_PlayNextNote
        # ; reload the vibrato delay counter

        self.HL = wChannelVibratoDelayCounterReloadValues
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.HL = wChannelVibratoDelayCounters
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a

        # 

        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	res BIT_PITCH_SLIDE_ON, [hl]

        # 	res BIT_PITCH_SLIDE_DECREASING, [hl]

        # 	; --- this section is only present in this copy of the sound engine

        self.A = self.C
        # Compare A with CHAN5
        # Jump to nz, .beginChecks
        self.A = [wLowHealthAlarm]
        # 	bit BIT_LOW_HEALTH_ALARM, a

        # 	ret nz

        # .beginChecks

        # 	; ---

        # self.Audio2_sound_ret()
        return
        # 

        # LABEL: Audio2_sound_ret
        # self.Audio2_GetNextMusicByte()
        self.D = self.A
        # Compare A with sound_ret_cmd
        # Jump to nz, Audio2_sound_call
        self.B = 0
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_SOUND_CALL, [hl]

        # Jump to nz, .returnFromCall
        self.A = self.C
        # Compare A with CHAN4
        # Jump to nc, .noiseOrSfxChannel
        # Jump to .disableChannelOutput
        # .noiseOrSfxChannel

        # 	res BIT_NOISE_OR_SFX, [hl]

        self.HL = wChannelFlags2
        self.HL = (self.HL + BC) & 0xFF
        # 	res BIT_EXECUTE_MUSIC, [hl]

        # Compare A with CHAN7
        # Jump to nz, .skipSfxChannel3
        # ; restart hardware channel 3 (wave channel) output

        self.A = AUD3ENA_OFF
        # 	ldh [rAUD3ENA], a

        self.A = AUD3ENA_ON
        # 	ldh [rAUD3ENA], a

        # .skipSfxChannel3

        # Jump to nz, .dontDisable
        self.A = [wDisableChannelOutputWhenSfxEnds]
        self.A = self.A & self.A
        # Jump to z, .dontDisable
        self.A = 0
        # 	ld [wDisableChannelOutputWhenSfxEnds], a

        # Jump to .disableChannelOutput
        # .dontDisable

        # Jump to .afterDisable
        # .returnFromCall

        # 	res BIT_SOUND_CALL, [hl]

        self.D = 0x0
        self.A = self.C
        # 	add a

        self.E = self.A
        self.HL = wChannelCommandPointers
        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: push hl  #  store current channel address
        self.HL = wChannelReturnAddresses
        self.HL = (self.HL + DE) & 0xFF
        self.E = self.L
        self.D = self.H
        # Stack operation: pop hl
        self.A = [de]
        # 	ld [hli], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ld [hl], a ; loads channel address to return to

        # Jump to Audio2_sound_ret
        # .disableChannelOutput

        self.HL = Audio2_HWChannelDisableMasks
        self.HL = (self.HL + BC) & 0xFF
        # 	ldh a, [rAUDTERM]

        self.A = self.A & [HL]
        # 	ldh [rAUDTERM], a

        # .afterDisable

        self.A = [wChannelSoundIDs + CHAN5]
        # Compare A with CRY_SFX_START
        # Jump to nc, .maybeCry
        # Jump to .skipCry
        # .maybeCry

        self.A = [wChannelSoundIDs + CHAN5]
        # Compare A with CRY_SFX_END
        # Jump to z, .skipCry
        # Jump to c, .cry
        # Jump to .skipCry
        # .cry

        self.A = self.C
        # Compare A with CHAN5
        # Jump to z, .skipRewind
        # self.Audio2_GoBackOneCommandIfCry()
        # 	ret c

        # .skipRewind

        self.A = [wSavedVolume]
        # 	ldh [rAUDVOL], a

        self.A = 0
        # 	ld [wSavedVolume], a

        # .skipCry

        self.HL = wChannelSoundIDs
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], b

        return
        # 

        # LABEL: Audio2_sound_call
        # Compare A with sound_call_cmd
        # Jump to nz, Audio2_sound_loop
        # self.Audio2_GetNextMusicByte()
        # Stack operation: push af
        # self.Audio2_GetNextMusicByte()
        self.D = self.A
        # Stack operation: pop af
        self.E = self.A
        # Stack operation: push de  #  store pointer
        self.D = 0x0
        self.A = self.C
        # 	add a

        self.E = self.A
        self.HL = wChannelCommandPointers
        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: push hl
        self.HL = wChannelReturnAddresses
        self.HL = (self.HL + DE) & 0xFF
        self.E = self.L
        self.D = self.H
        # Stack operation: pop hl
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hld]
        # 	ld [de], a ; copy current channel address

        # Stack operation: pop de
        # 	ld [hl], e

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], d ; overwrite current address with pointer

        self.B = 0x0
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	set BIT_SOUND_CALL, [hl] ; set the call flag

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_sound_loop
        # Compare A with sound_loop_cmd
        # Jump to nz, Audio2_note_type
        # self.Audio2_GetNextMusicByte()
        self.E = self.A
        self.A = self.A & self.A
        # Jump to z, .infiniteLoop
        self.B = 0
        self.HL = wChannelLoopCounters
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Compare A with e
        # Jump to nz, .loopAgain
        self.A = 0x1  #  if no more loops to make,
        # 	ld [hl], a

        # self.Audio2_GetNextMusicByte()  #  skip pointer
        # self.Audio2_GetNextMusicByte()
        # Jump to Audio2_sound_ret
        # .loopAgain ; inc loop count

        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a

        # 	; fall through

        # .infiniteLoop ; overwrite current address with pointer

        # self.Audio2_GetNextMusicByte()
        # Stack operation: push af
        # self.Audio2_GetNextMusicByte()
        self.B = self.A
        self.D = 0x0
        self.A = self.C
        # 	add a

        self.E = self.A
        self.HL = wChannelCommandPointers
        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: pop af
        # 	ld [hli], a

        # 	ld [hl], b

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_note_type
        self.A = self.A & $F0
        # Compare A with note_type_cmd
        # Jump to nz, Audio2_toggle_perfect_pitch
        self.A = self.D
        self.A = self.A & $F
        self.B = 0x0
        self.HL = wChannelNoteSpeeds
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a ; store low nibble as speed

        self.A = self.C
        # Compare A with CHAN4
        # Jump to z, .noiseChannel  #  noise channel has 0 params
        # self.Audio2_GetNextMusicByte()
        self.D = self.A
        self.A = self.C
        # Compare A with CHAN3
        # Jump to z, .musicChannel3
        # Compare A with CHAN7
        # Jump to nz, .skipChannel3
        self.HL = wSfxWaveInstrument
        # Jump to .channel3
        # .musicChannel3

        self.HL = wMusicWaveInstrument
        # .channel3

        self.A = self.D
        self.A = self.A & $F
        # 	ld [hl], a ; store low nibble of param as wave instrument

        self.A = self.D
        self.A = self.A & $30
        # 	sla a

        self.D = self.A
        # 	; fall through

        # 

        # 	; if channel 3, store high nibble as volume

        # 	; else, store volume (high nibble) and fade (low nibble)

        # .skipChannel3

        self.B = 0
        self.HL = wChannelVolumes
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], d

        # .noiseChannel

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_toggle_perfect_pitch
        self.A = self.D
        # Compare A with toggle_perfect_pitch_cmd
        # Jump to nz, Audio2_vibrato
        self.B = 0
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	xor 1 << BIT_PERFECT_PITCH

        # 	ld [hl], a

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_vibrato
        # Compare A with vibrato_cmd
        # Jump to nz, Audio2_pitch_slide
        # self.Audio2_GetNextMusicByte()
        self.B = 0
        self.HL = wChannelVibratoDelayCounters
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a ; store delay

        self.HL = wChannelVibratoDelayCounterReloadValues
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a ; store delay

        # self.Audio2_GetNextMusicByte()
        self.D = self.A
        # 

        # ; The high nybble of the command byte is the extent of the vibrato.

        # ; Let n be the extent.

        # ; The upper nybble of the channel's byte in the wChannelVibratoExtents

        # ; array will store the extent above the note: (n / 2) + (n % 2).

        # ; The lower nybble will store the extent below the note: (n / 2).

        # ; These two values add to the total extent, n.

        self.A = self.A & $F0
        # 	swap a

        self.B = 0
        self.HL = wChannelVibratoExtents
        self.HL = (self.HL + BC) & 0xFF
        # 	srl a

        self.E = self.A
        # 	adc b

        # 	swap a

        self.A = self.A | self.E
        # 	ld [hl], a

        # 

        # ; The low nybble of the command byte is the rate of the vibrato.

        # ; The high and low nybbles of the channel's byte in the wChannelVibratoRates

        # ; array are both initialised to this value because the high nybble is the

        # ; counter reload value and the low nybble is the counter itself, which should

        # ; start at its value upon reload.

        self.A = self.D
        self.A = self.A & $F
        self.D = self.A
        self.HL = wChannelVibratoRates
        self.HL = (self.HL + BC) & 0xFF
        # 	swap a

        self.A = self.A | self.D
        # 	ld [hl], a

        # 

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_pitch_slide
        # Compare A with pitch_slide_cmd
        # Jump to nz, Audio2_duty_cycle
        # self.Audio2_GetNextMusicByte()
        self.B = 0
        self.HL = wChannelPitchSlideLengthModifiers
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a

        # self.Audio2_GetNextMusicByte()
        self.D = self.A
        self.A = self.A & $F0
        # 	swap a

        self.B = self.A
        self.A = self.D
        self.A = self.A & $F
        # self.Audio2_CalculateFrequency()
        self.B = 0
        self.HL = wChannelPitchSlideTargetFrequencyHighBytes
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], d

        self.HL = wChannelPitchSlideTargetFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], e

        self.B = 0
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	set BIT_PITCH_SLIDE_ON, [hl]

        # self.Audio2_GetNextMusicByte()
        self.D = self.A
        # Jump to Audio2_note_length
        # 

        # LABEL: Audio2_duty_cycle
        # Compare A with duty_cycle_cmd
        # Jump to nz, Audio2_tempo
        # self.Audio2_GetNextMusicByte()
        # 	rrca

        # 	rrca

        self.A = self.A & $C0
        self.B = 0
        self.HL = wChannelDutyCycles
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a ; store duty cycle

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_tempo
        # Compare A with tempo_cmd
        # Jump to nz, Audio2_stereo_panning
        self.A = self.C
        # Compare A with CHAN5
        # Jump to nc, .sfxChannel
        # self.Audio2_GetNextMusicByte()
        # 	ld [wMusicTempo], a ; store first param

        # self.Audio2_GetNextMusicByte()
        # 	ld [wMusicTempo + 1], a ; store second param

        self.A = 0
        # 	ld [wChannelNoteDelayCountersFractionalPart], a ; clear RAM

        # 	ld [wChannelNoteDelayCountersFractionalPart + 1], a

        # 	ld [wChannelNoteDelayCountersFractionalPart + 2], a

        # 	ld [wChannelNoteDelayCountersFractionalPart + 3], a

        # Jump to .musicChannelDone
        # .sfxChannel

        # self.Audio2_GetNextMusicByte()
        # 	ld [wSfxTempo], a ; store first param

        # self.Audio2_GetNextMusicByte()
        # 	ld [wSfxTempo + 1], a ; store second param

        self.A = 0
        # 	ld [wChannelNoteDelayCountersFractionalPart + 4], a ; clear RAM

        # 	ld [wChannelNoteDelayCountersFractionalPart + 5], a

        # 	ld [wChannelNoteDelayCountersFractionalPart + 6], a

        # 	ld [wChannelNoteDelayCountersFractionalPart + 7], a

        # .musicChannelDone

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_stereo_panning
        # Compare A with stereo_panning_cmd
        # Jump to nz, Audio2_unknownmusic0xef
        # self.Audio2_GetNextMusicByte()
        # 	ld [wStereoPanning], a ; store panning

        # Jump to Audio2_sound_ret
        # 

        # ; this appears to never be used

        # LABEL: Audio2_unknownmusic0xef
        # Compare A with unknownmusic0xef_cmd
        # Jump to nz, Audio2_duty_cycle_pattern
        # self.Audio2_GetNextMusicByte()
        # Stack operation: push bc
        # self.Audio2_PlaySound()
        # Stack operation: pop bc
        self.A = [wDisableChannelOutputWhenSfxEnds]
        self.A = self.A & self.A
        # Jump to nz, .skip
        self.A = [wChannelSoundIDs + CHAN8]
        # 	ld [wDisableChannelOutputWhenSfxEnds], a

        self.A = 0
        # 	ld [wChannelSoundIDs + CHAN8], a

        # .skip

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_duty_cycle_pattern
        # Compare A with duty_cycle_pattern_cmd
        # Jump to nz, Audio2_volume
        # self.Audio2_GetNextMusicByte()
        self.B = 0
        self.HL = wChannelDutyCyclePatterns
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a ; store full pattern

        self.A = self.A & %11000000
        self.HL = wChannelDutyCycles
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a ; store first duty cycle

        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	set BIT_ROTATE_DUTY_CYCLE, [hl]

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_volume
        # Compare A with volume_cmd
        # Jump to nz, Audio2_execute_music
        # self.Audio2_GetNextMusicByte()
        # 	ldh [rAUDVOL], a ; store volume

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_execute_music
        # Compare A with execute_music_cmd
        # Jump to nz, Audio2_octave
        self.B = 0x0
        self.HL = wChannelFlags2
        self.HL = (self.HL + BC) & 0xFF
        # 	set BIT_EXECUTE_MUSIC, [hl]

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_octave
        self.A = self.A & $F0
        # Compare A with octave_cmd
        # Jump to nz, Audio2_sfx_note
        self.HL = wChannelOctaves
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.D
        self.A = self.A & $F
        # 	ld [hl], a ; store low nibble as octave

        # Jump to Audio2_sound_ret
        # 

        # ; sfx_note is either square_note or noise_note depending on the channel

        # LABEL: Audio2_sfx_note
        # Compare A with sfx_note_cmd
        # Jump to nz, Audio2_pitch_sweep
        self.A = self.C
        # Compare A with CHAN4  #  is this a noise or sfx channel?
        # Jump to c, Audio2_pitch_sweep  #  no
        self.B = 0
        self.HL = wChannelFlags2
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_EXECUTE_MUSIC, [hl] ; is execute_music being used?

        # Jump to nz, Audio2_pitch_sweep  #  yes
        # self.Audio2_note_length()
        # 

        # ; This code seems to do the same thing as what Audio2_ApplyDutyCycleAndSoundLength

        # ; does below.

        self.D = self.A
        self.B = 0
        self.HL = wChannelDutyCycles
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A | self.D
        self.D = self.A
        self.B = REG_DUTY_SOUND_LEN
        # self.Audio2_GetRegisterPointer()
        # 	ld [hl], d

        # 

        # self.Audio2_GetNextMusicByte()
        self.D = self.A
        self.B = REG_VOLUME_ENVELOPE
        # self.Audio2_GetRegisterPointer()
        # 	ld [hl], d

        # self.Audio2_GetNextMusicByte()
        self.E = self.A
        self.A = self.C
        # Compare A with CHAN8
        self.A = 0
        # Jump to z, .skip
        # ; Channels 1 through 3 have 2 registers that control frequency, but the noise

        # ; channel a single register (the polynomial counter) that controls frequency,

        # ; so this command has one less byte on the noise channel.

        # Stack operation: push de
        # self.Audio2_GetNextMusicByte()
        # Stack operation: pop de
        # .skip

        self.D = self.A
        # Stack operation: push de
        # self.Audio2_ApplyDutyCycleAndSoundLength()
        # self.Audio2_EnableChannelOutput()
        # Stack operation: pop de
        # self.Audio2_ApplyWavePatternAndFrequency()
        return
        # 

        # LABEL: Audio2_pitch_sweep
        self.A = self.C
        # Compare A with CHAN5
        # Jump to c, Audio2_note  #  if not a sfx
        self.A = self.D
        # Compare A with pitch_sweep_cmd
        # Jump to nz, Audio2_note
        self.B = 0x0
        self.HL = wChannelFlags2
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_EXECUTE_MUSIC, [hl]

        # Jump to nz, Audio2_note  #  no
        # self.Audio2_GetNextMusicByte()
        # 	ldh [rAUD1SWEEP], a

        # Jump to Audio2_sound_ret
        # 

        # LABEL: Audio2_note
        self.A = self.C
        # Compare A with CHAN4
        # Jump to nz, Audio2_note_length  #  if not noise channel
        self.A = self.D
        self.A = self.A & $F0
        # Compare A with drum_note_cmd
        # Jump to z, .drum_note
        # Jump to nc, Audio2_note_length
        # 

        # 	; this executes when on the noise channel and

        # 	; the command id is less than drum_note_cmd ($b0)

        # 	; in this case, the upper nybble is used as the noise instrument ($1-$a)

        # 	; and the lower nybble is the length minus 1 (0-15)

        # 	; however, this doesn't work for instrument #2 because the command id

        # 	; is captured by the noise_note command (command id $2x)

        # 	; this essentially acts like a drum_note command that is only 1 byte

        # 	; instead of 2 and can only be used with instruments 1 and 3 through 10

        # 	; this is unused by the game

        # 	swap a

        self.B = self.A
        self.A = self.D
        self.A = self.A & $F
        self.D = self.A
        self.A = self.B
        # Stack operation: push de
        # Stack operation: push bc
        # Jump to .playDnote
        # 

        # .drum_note

        self.A = self.D
        self.A = self.A & $F
        # Stack operation: push af
        # Stack operation: push bc
        # self.Audio2_GetNextMusicByte()  #  get drum_note instrument
        # .playDnote

        self.D = self.A
        self.A = [wDisableChannelOutputWhenSfxEnds]
        self.A = self.A & self.A
        # Jump to nz, .skipDnote
        self.A = self.D
        # self.Audio2_PlaySound()
        # .skipDnote

        # Stack operation: pop bc
        # Stack operation: pop de
        # 

        # LABEL: Audio2_note_length
        self.A = self.D
        # Stack operation: push af
        self.A = self.A & $F
        self.A = (self.A + 1) & 0xFF
        self.B = 0
        self.E = self.A  #  store note length (in 16ths)
        self.D = self.B
        self.HL = wChannelNoteSpeeds
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.L = self.B
        # self.Audio2_MultiplyAdd()
        self.A = self.C
        # Compare A with CHAN5
        # Jump to nc, .sfxChannel
        self.A = [wMusicTempo]
        self.D = self.A
        self.A = [wMusicTempo + 1]
        self.E = self.A
        # Jump to .skip
        # .sfxChannel

        self.D = 0x1
        self.E = 0x0
        # Compare A with CHAN8
        # Jump to z, .skip  #  if noise channel
        # self.Audio2_SetSfxTempo()
        self.A = [wSfxTempo]
        self.D = self.A
        self.A = [wSfxTempo + 1]
        self.E = self.A
        # .skip

        self.A = self.L  #  a = note_length * note_speed
        self.B = 0
        self.HL = wChannelNoteDelayCountersFractionalPart
        self.HL = (self.HL + BC) & 0xFF
        self.L = [hl]
        # self.Audio2_MultiplyAdd()
        self.E = self.L
        self.D = self.H  #  de = note_delay_frac_part + (note_length * note_speed * tempo)
        self.HL = wChannelNoteDelayCountersFractionalPart
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], e

        self.A = self.D
        self.HL = wChannelNoteDelayCounters
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelFlags2
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_EXECUTE_MUSIC, [hl]

        # Jump to nz, Audio2_note_pitch
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_NOISE_OR_SFX, [hl]

        # Jump to z, Audio2_note_pitch
        # Stack operation: pop hl
        return
        # 

        # LABEL: Audio2_note_pitch
        # Stack operation: pop af
        self.A = self.A & $F0
        # Compare A with rest_cmd
        # Jump to nz, .notRest
        self.A = self.C
        # Compare A with CHAN5
        # Jump to nc, .next
        # ; If this isn't an SFX channel, try the corresponding SFX channel.

        self.HL = wChannelSoundIDs + CHAN5
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to nz, .done
        # 	; fall through

        # .next

        self.A = self.C
        # Compare A with CHAN3
        # Jump to z, .channel3
        # Compare A with CHAN7
        # Jump to nz, .notChannel3
        # .channel3

        self.B = 0
        self.HL = Audio2_HWChannelDisableMasks
        self.HL = (self.HL + BC) & 0xFF
        # 	ldh a, [rAUDTERM]

        self.A = self.A & [HL]
        # 	ldh [rAUDTERM], a ; disable hardware channel 3's output

        # Jump to .done
        # .notChannel3

        self.B = REG_VOLUME_ENVELOPE
        # self.Audio2_GetRegisterPointer()
        self.A = 0x8  #  fade in sound
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = 0x80  #  restart sound
        # 	ld [hl], a

        # .done

        return
        # .notRest

        # 	swap a

        self.B = 0
        self.HL = wChannelOctaves
        self.HL = (self.HL + BC) & 0xFF
        self.B = [hl]
        # self.Audio2_CalculateFrequency()
        self.B = 0
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_PITCH_SLIDE_ON, [hl]

        # Jump to z, .skipPitchSlide
        # self.Audio2_InitPitchSlideVars()
        # .skipPitchSlide

        # Stack operation: push de
        self.A = self.C
        # Compare A with CHAN5
        # Jump to nc, .sfxChannel  #  if sfx channel
        # ; If this isn't an SFX channel, try the corresponding SFX channel.

        self.HL = wChannelSoundIDs + CHAN5
        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to nz, .noSfx
        # Jump to .sfxChannel
        # .noSfx

        # Stack operation: pop de
        return
        # .sfxChannel

        self.B = 0
        self.HL = wChannelVolumes
        self.HL = (self.HL + BC) & 0xFF
        self.D = [hl]
        self.B = REG_VOLUME_ENVELOPE
        # self.Audio2_GetRegisterPointer()
        # 	ld [hl], d

        # self.Audio2_ApplyDutyCycleAndSoundLength()
        # self.Audio2_EnableChannelOutput()
        # Stack operation: pop de
        self.B = 0x0
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_PERFECT_PITCH, [hl] ; has toggle_perfect_pitch been used?

        # Jump to z, .skipFrequencyInc
        self.E = (self.E + 1) & 0xFF  #  if yes, increment the frequency by 1
        # Jump to nc, .skipFrequencyInc  #  Likely a mistake, because `inc` does not set flag C.
        # 	                            ; Fortunately this does not seem to affect any notes that actually occur.

        self.D = (self.D + 1) & 0xFF
        # .skipFrequencyInc

        self.HL = wChannelFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], e

        # self.Audio2_ApplyWavePatternAndFrequency()
        return
        # 

        # LABEL: Audio2_EnableChannelOutput
        self.B = 0
        self.HL = Audio2_HWChannelEnableMasks
        self.HL = (self.HL + BC) & 0xFF
        # 	ldh a, [rAUDTERM]

        self.A = self.A | [HL]  #  set this channel's bits
        self.D = self.A
        self.A = self.C
        # Compare A with CHAN8
        # Jump to z, .noiseChannelOrNoSfx
        # Compare A with CHAN5
        # Jump to nc, .skip  #  if sfx channel
        # ; If this isn't an SFX channel, try the corresponding SFX channel.

        self.HL = wChannelSoundIDs + CHAN5
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to nz, .skip
        # .noiseChannelOrNoSfx

        # ; If this is the SFX noise channel or a music channel whose corresponding

        # ; SFX channel is off, apply stereo panning.

        self.A = [wStereoPanning]
        self.HL = Audio2_HWChannelEnableMasks
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.A & [HL]
        self.D = self.A
        # 	ldh a, [rAUDTERM]

        self.HL = Audio2_HWChannelDisableMasks
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.A & [HL]  #  reset this channel's output bits
        self.A = self.A | self.D  #  set this channel's output bits that enabled in [wStereoPanning]
        self.D = self.A
        # .skip

        self.A = self.D
        # 	ldh [rAUDTERM], a

        return
        # 

        # LABEL: Audio2_ApplyDutyCycleAndSoundLength
        self.B = 0
        self.HL = wChannelNoteDelayCounters  #  use the note delay as sound length
        self.HL = (self.HL + BC) & 0xFF
        self.D = [hl]
        self.A = self.C
        # Compare A with CHAN3
        # Jump to z, .skipDuty  #  if music channel 3
        # Compare A with CHAN7
        # Jump to z, .skipDuty  #  if sfx channel 3
        # ; include duty cycle (except on channel 3 which doesn't have it)

        self.A = self.D
        self.A = self.A & $3F
        self.D = self.A
        self.HL = wChannelDutyCycles
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A | self.D
        self.D = self.A
        # .skipDuty

        self.B = REG_DUTY_SOUND_LEN
        # self.Audio2_GetRegisterPointer()
        # 	ld [hl], d

        return
        # 

        # LABEL: Audio2_ApplyWavePatternAndFrequency
        self.A = self.C
        # Compare A with CHAN3
        # Jump to z, .channel3
        # Compare A with CHAN7
        # Jump to nz, .notChannel3
        # 	; fall through

        # .channel3

        # Stack operation: push de
        self.DE = wMusicWaveInstrument
        # Compare A with CHAN3
        # Jump to z, .next
        self.DE = wSfxWaveInstrument
        # .next

        self.A = [de]
        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = Audio2_WavePointers
        self.HL = (self.HL + DE) & 0xFF
        self.E = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.D = [hl]
        self.HL = _AUD3WAVERAM
        self.B = AUD3WAVE_SIZE - 1
        self.A = 0x0  #  stop hardware channel 3
        # 	ldh [rAUD3ENA], a

        # .loop

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        self.A = self.B
        self.B = (self.B - 1) & 0xFF
        self.A = self.A & self.A
        # Jump to nz, .loop
        self.A = AUD3ENA_ON  #  start hardware channel 3
        # 	ldh [rAUD3ENA], a

        # Stack operation: pop de
        # .notChannel3

        self.A = self.D
        self.A = self.A | $80  #  use counter mode (i.e. disable output when the counter reaches 0)
        self.A = self.A & $C7  #  zero the unused bits in the register
        self.D = self.A
        self.B = REG_FREQUENCY_LO
        # self.Audio2_GetRegisterPointer()
        # 	ld [hl], e ; store frequency low byte

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], d ; store frequency high byte

        # 	; --- this section is only present in this copy of the sound engine

        self.A = self.C
        # Compare A with CHAN5
        # Jump to c, .musicChannel
        # self.Audio2_ApplyFrequencyModifier()
        # .musicChannel

        # 	; ---

        return
        # 

        # ; --- this section is only present in this copy of the sound engine

        # ; unused

        # LABEL: Audio2_ResetCryModifiers
        self.A = self.C
        # Compare A with CHAN5
        # Jump to nz, .skip
        self.A = [wLowHealthAlarm]
        # 	bit BIT_LOW_HEALTH_ALARM, a

        # Jump to z, .skip
        self.A = 0
        # 	ld [wFrequencyModifier], a

        self.A = 0x80
        # 	ld [wTempoModifier], a

        # .skip

        return
        # ; ---

        # 

        # LABEL: Audio2_SetSfxTempo
        # self.Audio2_IsCry()
        # Jump to c, .skipCryCheck
        # self.Audio2_IsBattleSFX()
        # Jump to nc, .notCry
        # .skipCryCheck

        self.D = 0
        self.A = [wTempoModifier]
        # 	add $80

        # Jump to nc, .next
        self.D = (self.D + 1) & 0xFF
        # .next

        # 	ld [wSfxTempo + 1], a

        self.A = self.D
        # 	ld [wSfxTempo], a

        # Jump to .done
        # .notCry

        self.A = 0
        # 	ld [wSfxTempo + 1], a

        self.A = 0x1
        # 	ld [wSfxTempo], a

        # .done

        return
        # 

        # LABEL: Audio2_ApplyFrequencyModifier
        # self.Audio2_IsCry()
        # Jump to c, .skipCryCheck
        # self.Audio2_IsBattleSFX()
        # Jump to nc, .done
        # .skipCryCheck

        # ; if playing a cry, add the cry's frequency modifier

        self.A = [wFrequencyModifier]
        # 	add e

        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        self.HL = (self.HL - 1) & 0xFF
        self.E = self.A
        # 	ld [hl], e

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], d

        # .done

        return
        # 

        # LABEL: Audio2_GoBackOneCommandIfCry
        # self.Audio2_IsCry()
        # Jump to nc, .done
        self.HL = wChannelCommandPointers
        self.E = self.C
        self.D = 0
        # 	sla e

        # 	rl d

        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        self.A = (self.A - 1) & 0xFF
        # 	ld [hl], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # 	sbc 0

        # 	ld [hl], a

        # 	scf

        return
        # .done

        # 	scf

        # 	ccf

        return
        # 

        # LABEL: Audio2_IsCry
        # ; Returns whether the currently playing audio is a cry in carry.

        self.A = [wChannelSoundIDs + CHAN5]
        # Compare A with CRY_SFX_START
        # Jump to nc, .next
        # Jump to .no
        # .next

        # Compare A with CRY_SFX_END
        # Jump to z, .no
        # Jump to c, .yes
        # .no

        # 	scf

        # 	ccf

        return
        # .yes

        # 	scf

        return
        # 

        # ; --- this section is only present in this copy of the sound engine

        # LABEL: Audio2_IsBattleSFX
        # ; Returns whether the currently playing audio is a battle sfx in carry.

        self.A = [wChannelSoundIDs + CHAN8]
        self.B = self.A
        self.A = [wChannelSoundIDs + CHAN5]
        self.A = self.A | self.B
        # Compare A with BATTLE_SFX_START
        # Jump to nc, .next
        # Jump to .no
        # .next

        # Compare A with BATTLE_SFX_END
        # Jump to z, .no
        # Jump to c, .yes
        # .no

        # 	scf

        # 	ccf

        return
        # .yes

        # 	scf

        return
        # ; ---

        # 

        # LABEL: Audio2_ApplyPitchSlide
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	bit BIT_PITCH_SLIDE_DECREASING, [hl]

        # Jump to nz, .frequencyDecreasing
        # ; frequency increasing

        self.HL = wChannelPitchSlideCurrentFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        self.E = [hl]
        self.HL = wChannelPitchSlideCurrentFrequencyHighBytes
        self.HL = (self.HL + BC) & 0xFF
        self.D = [hl]
        self.HL = wChannelPitchSlideFrequencySteps
        self.HL = (self.HL + BC) & 0xFF
        self.L = [hl]
        self.H = self.B
        self.HL = (self.HL + DE) & 0xFF
        self.D = self.H
        self.E = self.L
        self.HL = wChannelPitchSlideCurrentFrequencyFractionalPart
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: push hl
        self.HL = wChannelPitchSlideFrequencyStepsFractionalPart
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Stack operation: pop hl
        # 	add [hl]

        # 	ld [hl], a

        self.A = 0
        # 	adc e

        self.E = self.A
        self.A = 0
        # 	adc d

        self.D = self.A
        self.HL = wChannelPitchSlideTargetFrequencyHighBytes
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Compare A with d
        # Jump to c, .reachedTargetFrequency
        # Jump to nz, .applyUpdatedFrequency
        self.HL = wChannelPitchSlideTargetFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Compare A with e
        # Jump to c, .reachedTargetFrequency
        # Jump to .applyUpdatedFrequency
        # .frequencyDecreasing

        self.HL = wChannelPitchSlideCurrentFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.HL = wChannelPitchSlideCurrentFrequencyHighBytes
        self.HL = (self.HL + BC) & 0xFF
        self.D = [hl]
        self.HL = wChannelPitchSlideFrequencySteps
        self.HL = (self.HL + BC) & 0xFF
        self.E = [hl]
        self.A = (self.A - self.E) & 0xFF
        self.E = self.A
        self.A = self.D
        # 	sbc b

        self.D = self.A
        self.HL = wChannelPitchSlideFrequencyStepsFractionalPart
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	add a

        # 	ld [hl], a

        self.A = self.E
        # 	sbc b

        self.E = self.A
        self.A = self.D
        # 	sbc b

        self.D = self.A
        self.HL = wChannelPitchSlideTargetFrequencyHighBytes
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.D
        # Compare A with [hl]
        # Jump to c, .reachedTargetFrequency
        # Jump to nz, .applyUpdatedFrequency
        self.HL = wChannelPitchSlideTargetFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.E
        # Compare A with [hl]
        # Jump to c, .reachedTargetFrequency
        # .applyUpdatedFrequency

        self.HL = wChannelPitchSlideCurrentFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], e

        self.HL = wChannelPitchSlideCurrentFrequencyHighBytes
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], d

        self.B = REG_FREQUENCY_LO
        # self.Audio2_GetRegisterPointer()
        self.A = self.E
        # 	ld [hli], a

        # 	ld [hl], d

        return
        # .reachedTargetFrequency

        # ; Turn off pitch slide when the target frequency has been reached.

        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	res BIT_PITCH_SLIDE_ON, [hl]

        # 	res BIT_PITCH_SLIDE_DECREASING, [hl]

        return
        # 

        # LABEL: Audio2_InitPitchSlideVars
        self.HL = wChannelPitchSlideCurrentFrequencyHighBytes
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], d

        self.HL = wChannelPitchSlideCurrentFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], e

        self.HL = wChannelNoteDelayCounters
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.HL = wChannelPitchSlideLengthModifiers
        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - [HL]) & 0xFF
        # Jump to nc, .next
        self.A = 1
        # .next

        # 	ld [hl], a

        self.HL = wChannelPitchSlideTargetFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.E
        self.A = (self.A - [HL]) & 0xFF
        self.E = self.A
        self.A = self.D
        # 	sbc b

        self.HL = wChannelPitchSlideTargetFrequencyHighBytes
        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - [HL]) & 0xFF
        # Jump to c, .targetFrequencyGreater
        self.D = self.A
        self.B = 0
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	set BIT_PITCH_SLIDE_DECREASING, [hl]

        # Jump to .next2
        # .targetFrequencyGreater

        # ; If the target frequency is greater, subtract the current frequency from

        # ; the target frequency to get the absolute difference.

        self.HL = wChannelPitchSlideCurrentFrequencyHighBytes
        self.HL = (self.HL + BC) & 0xFF
        self.D = [hl]
        self.HL = wChannelPitchSlideCurrentFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        self.E = [hl]
        self.HL = wChannelPitchSlideTargetFrequencyLowBytes
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = (self.A - self.E) & 0xFF
        self.E = self.A
        # 

        # ; Bug. Instead of borrowing from the high byte of the target frequency as it

        # ; should, it borrows from the high byte of the current frequency instead.

        # ; This means that the result will be 0x200 greater than it should be if the

        # ; low byte of the current frequency is greater than the low byte of the

        # ; target frequency.

        self.A = self.D
        # 	sbc b

        self.D = self.A
        # 

        self.HL = wChannelPitchSlideTargetFrequencyHighBytes
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = (self.A - self.D) & 0xFF
        self.D = self.A
        self.B = 0
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	res BIT_PITCH_SLIDE_DECREASING, [hl]

        # 

        # .next2

        self.HL = wChannelPitchSlideLengthModifiers
        self.HL = (self.HL + BC) & 0xFF
        # .divideLoop

        self.B = (self.B + 1) & 0xFF
        self.A = self.E
        self.A = (self.A - [HL]) & 0xFF
        self.E = self.A
        # Jump to nc, .divideLoop
        self.A = self.D
        self.A = self.A & self.A
        # Jump to z, .doneDividing
        self.A = (self.A - 1) & 0xFF
        self.D = self.A
        # Jump to .divideLoop
        # .doneDividing

        self.A = self.E  #  a = remainder - dividend
        # 	add [hl]

        self.D = self.B  #  d = quotient + 1
        self.B = 0
        self.HL = wChannelPitchSlideFrequencySteps
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], d ; store quotient + 1

        self.HL = wChannelPitchSlideFrequencyStepsFractionalPart
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a ; store remainder - dividend

        self.HL = wChannelPitchSlideCurrentFrequencyFractionalPart
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a ; store remainder - dividend

        return
        # 

        # LABEL: Audio2_ApplyDutyCyclePattern
        self.B = 0
        self.HL = wChannelDutyCyclePatterns
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	rlca

        # 	rlca

        # 	ld [hl], a

        self.A = self.A & $C0
        self.D = self.A
        self.B = REG_DUTY_SOUND_LEN
        # self.Audio2_GetRegisterPointer()
        self.A = [hl]
        self.A = self.A & $3F
        self.A = self.A | self.D
        # 	ld [hl], a

        return
        # 

        # LABEL: Audio2_GetNextMusicByte
        self.D = 0
        self.A = self.C
        # 	add a

        self.E = self.A
        self.HL = wChannelCommandPointers
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.E = self.A
        self.A = [hld]
        self.D = self.A
        self.A = [de]  #  get next music command
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hl], e ; store address of next command

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], d

        return
        # 

        # LABEL: Audio2_GetRegisterPointer
        # ; hl = address of hardware sound register b for software channel c

        self.A = self.C
        self.HL = Audio2_HWChannelBaseAddresses
        # 	add l

        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.L = self.A
        self.A = [hl]
        # 	add b

        self.L = self.A
        self.H = 0xff
        return
        # 

        # LABEL: Audio2_MultiplyAdd
        # ; hl = l + (a * de)

        self.H = 0
        # .loop

        # 	srl a

        # Jump to nc, .skipAdd
        self.HL = (self.HL + DE) & 0xFF
        # .skipAdd

        # 	sla e

        # 	rl d

        self.A = self.A & self.A
        # Jump to z, .done
        # Jump to .loop
        # .done

        return
        # 

        # LABEL: Audio2_CalculateFrequency
        # ; return the frequency for note a, octave b in de

        self.H = 0
        self.L = self.A
        self.HL = (self.HL + HL) & 0xFF
        self.D = self.H
        self.E = self.L
        self.HL = Audio2_Pitches
        self.HL = (self.HL + DE) & 0xFF
        self.E = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.D = [hl]
        self.A = self.B
        # .loop

        # Compare A with 7
        # Jump to z, .done
        # 	sra d

        # 	rr e

        self.A = (self.A + 1) & 0xFF
        # Jump to .loop
        # .done

        self.A = 8
        # 	add d

        self.D = self.A
        return
        # 

        # LABEL: Audio2_PlaySound:
        # 	ld [wSoundID], a

        # Compare A with SFX_STOP_ALL_MUSIC
        # Jump to z, .stopAllAudio
        # Compare A with MAX_SFX_ID_2
        # Jump to z, .playSfx
        # Jump to c, .playSfx
        # Compare A with $fe
        # Jump to z, .playMusic
        # Jump to nc, .playSfx
        # 

        # .playMusic

        self.A = 0
        # 	ld [wUnusedMusicByte], a

        # 	ld [wDisableChannelOutputWhenSfxEnds], a

        # 	ld [wMusicTempo + 1], a

        # 	ld [wMusicWaveInstrument], a

        # 	ld [wSfxWaveInstrument], a

        self.D = NUM_CHANNELS
        self.HL = wChannelReturnAddresses
        # self..FillMem()
        self.HL = wChannelCommandPointers
        # self..FillMem()
        self.D = NUM_MUSIC_CHANS
        self.HL = wChannelSoundIDs
        # self..FillMem()
        self.HL = wChannelFlags1
        # self..FillMem()
        self.HL = wChannelDutyCycles
        # self..FillMem()
        self.HL = wChannelDutyCyclePatterns
        # self..FillMem()
        self.HL = wChannelVibratoDelayCounters
        # self..FillMem()
        self.HL = wChannelVibratoExtents
        # self..FillMem()
        self.HL = wChannelVibratoRates
        # self..FillMem()
        self.HL = wChannelFrequencyLowBytes
        # self..FillMem()
        self.HL = wChannelVibratoDelayCounterReloadValues
        # self..FillMem()
        self.HL = wChannelFlags2
        # self..FillMem()
        self.HL = wChannelPitchSlideLengthModifiers
        # self..FillMem()
        self.HL = wChannelPitchSlideFrequencySteps
        # self..FillMem()
        self.HL = wChannelPitchSlideFrequencyStepsFractionalPart
        # self..FillMem()
        self.HL = wChannelPitchSlideCurrentFrequencyFractionalPart
        # self..FillMem()
        self.HL = wChannelPitchSlideCurrentFrequencyHighBytes
        # self..FillMem()
        self.HL = wChannelPitchSlideCurrentFrequencyLowBytes
        # self..FillMem()
        self.HL = wChannelPitchSlideTargetFrequencyHighBytes
        # self..FillMem()
        self.HL = wChannelPitchSlideTargetFrequencyLowBytes
        # self..FillMem()
        self.A = 0x1
        self.HL = wChannelLoopCounters
        # self..FillMem()
        self.HL = wChannelNoteDelayCounters
        # self..FillMem()
        self.HL = wChannelNoteSpeeds
        # self..FillMem()
        # 	ld [wMusicTempo], a

        self.A = 0xff
        # 	ld [wStereoPanning], a

        self.A = 0
        # 	ldh [rAUDVOL], a

        self.A = AUD1SWEEP_DOWN
        # 	ldh [rAUD1SWEEP], a

        self.A = 0
        # 	ldh [rAUDTERM], a

        self.A = 0
        # 	ldh [rAUD3ENA], a

        self.A = AUD3ENA_ON
        # 	ldh [rAUD3ENA], a

        self.A = 0x77
        # 	ldh [rAUDVOL], a

        # Jump to .playSoundCommon
        # 

        # .playSfx

        self.L = self.A
        self.E = self.A
        self.H = 0
        self.D = self.H
        self.HL = (self.HL + HL) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.DE = SFX_Headers_2
        self.HL = (self.HL + DE) & 0xFF
        self.A = self.H
        # 	ld [wSfxHeaderPointer], a

        self.A = self.L
        # 	ld [wSfxHeaderPointer + 1], a

        self.A = [hl]
        self.A = self.A & $C0
        # 	rlca

        # 	rlca

        self.C = self.A
        # .sfxChannelLoop

        self.D = self.C
        self.A = self.C
        # 	add a

        # 	add c

        self.C = self.A
        self.B = 0
        self.A = [wSfxHeaderPointer]
        self.H = self.A
        self.A = [wSfxHeaderPointer + 1]
        self.L = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.C = self.D
        self.A = [hl]
        self.A = self.A & $F
        self.E = self.A  #  software channel ID
        self.D = 0
        self.HL = wChannelSoundIDs
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .playChannel
        self.A = self.E
        # Compare A with CHAN8
        # Jump to nz, .notNoiseChannel
        self.A = [wSoundID]
        # Compare A with NOISE_INSTRUMENTS_END
        # Jump to nc, .notNoiseInstrument
        return
        # .notNoiseInstrument

        self.A = [hl]
        # Compare A with NOISE_INSTRUMENTS_END
        # Jump to z, .playChannel
        # Jump to c, .playChannel
        # .notNoiseChannel

        self.A = [wSoundID]
        # Compare A with [hl]
        # Jump to z, .playChannel
        # Jump to c, .playChannel
        return
        # .playChannel

        self.A = 0
        # Stack operation: push de
        self.H = self.D
        self.L = self.E
        self.HL = (self.HL + HL) & 0xFF
        self.D = self.H
        self.E = self.L
        self.HL = wChannelReturnAddresses
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hli], a

        # 	ld [hl], a

        self.HL = wChannelCommandPointers
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hli], a

        # 	ld [hl], a

        # Stack operation: pop de
        self.HL = wChannelSoundIDs
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelFlags1
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelDutyCycles
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelDutyCyclePatterns
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelVibratoDelayCounters
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelVibratoExtents
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelVibratoRates
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelFrequencyLowBytes
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelVibratoDelayCounterReloadValues
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelPitchSlideLengthModifiers
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelPitchSlideFrequencySteps
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelPitchSlideFrequencyStepsFractionalPart
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelPitchSlideCurrentFrequencyFractionalPart
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelPitchSlideCurrentFrequencyHighBytes
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelPitchSlideCurrentFrequencyLowBytes
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelPitchSlideTargetFrequencyHighBytes
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelPitchSlideTargetFrequencyLowBytes
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelFlags2
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.A = 0x1
        self.HL = wChannelLoopCounters
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelNoteDelayCounters
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = wChannelNoteSpeeds
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.A = self.E
        # Compare A with CHAN5
        # Jump to nz, .skipSweepDisable
        self.A = AUD1SWEEP_DOWN
        # 	ldh [rAUD1SWEEP], a ; sweep off

        # .skipSweepDisable

        self.A = self.C
        self.A = self.A & self.A
        # Jump to z, .playSoundCommon
        self.C = (self.C - 1) & 0xFF
        # Jump to .sfxChannelLoop
        # 

        # .stopAllAudio

        self.A = AUDENA_ON
        # 	ldh [rAUDENA], a ; sound hardware on

        # 	ldh [rAUD3ENA], a ; wave playback on

        self.A = 0
        # 	ldh [rAUDTERM], a ; no sound output

        # 	ldh [rAUD3LEVEL], a ; mute channel 3 (wave channel)

        self.A = AUD1SWEEP_DOWN
        # 	ldh [rAUD1SWEEP], a ; sweep off

        # 	ldh [rAUD1ENV], a ; mute channel 1 (pulse channel 1)

        # 	ldh [rAUD2ENV], a ; mute channel 2 (pulse channel 2)

        # 	ldh [rAUD4ENV], a ; mute channel 4 (noise channel)

        self.A = AUD1HIGH_LENGTH_ON
        # 	ldh [rAUD1HIGH], a ; counter mode

        # 	ldh [rAUD2HIGH], a

        # 	ldh [rAUD4GO], a

        self.A = 0x77
        # 	ldh [rAUDVOL], a ; full volume

        self.A = 0
        # 	ld [wUnusedMusicByte], a

        # 	ld [wDisableChannelOutputWhenSfxEnds], a

        # 	ld [wMuteAudioAndPauseMusic], a

        # 	ld [wMusicTempo + 1], a

        # 	ld [wSfxTempo + 1], a

        # 	ld [wMusicWaveInstrument], a

        # 	ld [wSfxWaveInstrument], a

        self.D = 0xa0
        self.HL = wChannelCommandPointers
        # self..FillMem()
        self.A = 0x1
        self.D = 0x18
        self.HL = wChannelNoteDelayCounters
        # self..FillMem()
        # 	ld [wMusicTempo], a

        # 	ld [wSfxTempo], a

        self.A = 0xff
        # 	ld [wStereoPanning], a

        return
        # 

        # ; fills d bytes at hl with a

        # .FillMem

        self.B = self.D
        # .loop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # .playSoundCommon

        self.A = [wSoundID]
        self.L = self.A
        self.E = self.A
        self.H = 0
        self.D = self.H
        self.HL = (self.HL + HL) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.DE = SFX_Headers_2
        self.HL = (self.HL + DE) & 0xFF
        self.E = self.L
        self.D = self.H
        self.HL = wChannelCommandPointers
        self.A = [de]  #  get channel number
        self.B = self.A
        # 	rlca

        # 	rlca

        self.A = self.A & $3
        self.C = self.A
        self.A = self.B
        self.A = self.A & $F
        self.B = self.C
        self.B = (self.B + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.C = 0
        # .commandPointerLoop

        # Compare A with c
        # Jump to z, .next
        self.C = (self.C + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .commandPointerLoop
        # .next

        # Stack operation: push hl
        # Stack operation: push bc
        # Stack operation: push af
        self.B = 0
        self.C = self.A
        self.HL = wChannelSoundIDs
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wSoundID]
        # 	ld [hl], a

        # Stack operation: pop af
        # Compare A with CHAN4
        # Jump to c, .skipSettingFlag
        self.HL = wChannelFlags1
        self.HL = (self.HL + BC) & 0xFF
        # 	set BIT_NOISE_OR_SFX, [hl]

        # .skipSettingFlag

        # Stack operation: pop bc
        # Stack operation: pop hl
        self.A = [de]  #  get channel pointer
        # 	ld [hli], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ld [hli], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        self.A = self.B
        self.A = self.A & self.A
        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # Jump to nz, .commandPointerLoop
        self.A = [wSoundID]
        # Compare A with CRY_SFX_START
        # Jump to nc, .maybeCry
        # Jump to .done
        # .maybeCry

        self.A = [wSoundID]
        # Compare A with CRY_SFX_END
        # Jump to z, .done
        # Jump to c, .cry
        # Jump to .done
        # .cry

        self.HL = wChannelSoundIDs + CHAN5
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        self.HL = wChannelCommandPointers + CHAN7 * 2  #  sfx wave channel pointer
        self.DE = Audio2_CryRet
        # 	ld [hl], e

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], d ; overwrite pointer to point to sound_ret

        self.A = [wSavedVolume]
        self.A = self.A & self.A
        # Jump to nz, .done
        # 	ldh a, [rAUDVOL]

        # 	ld [wSavedVolume], a

        self.A = 0x77
        # 	ldh [rAUDVOL], a ; full volume

        # .done

        return
        # 

        # LABEL: Audio2_CryRet
        # 	sound_ret

        # 

        # LABEL: Audio2_HWChannelBaseAddresses
        # ; the low bytes of each HW channel's base address

        # 	db HW_CH1_BASE, HW_CH2_BASE, HW_CH3_BASE, HW_CH4_BASE ; channels 0-3

        # 	db HW_CH1_BASE, HW_CH2_BASE, HW_CH3_BASE, HW_CH4_BASE ; channels 4-7

        # 

        # LABEL: Audio2_HWChannelDisableMasks
        # 	db HW_CH1_DISABLE_MASK, HW_CH2_DISABLE_MASK, HW_CH3_DISABLE_MASK, HW_CH4_DISABLE_MASK ; channels 0-3

        # 	db HW_CH1_DISABLE_MASK, HW_CH2_DISABLE_MASK, HW_CH3_DISABLE_MASK, HW_CH4_DISABLE_MASK ; channels 4-7

        # 

        # LABEL: Audio2_HWChannelEnableMasks
        # 	db HW_CH1_ENABLE_MASK, HW_CH2_ENABLE_MASK, HW_CH3_ENABLE_MASK, HW_CH4_ENABLE_MASK ; channels 0-3

        # 	db HW_CH1_ENABLE_MASK, HW_CH2_ENABLE_MASK, HW_CH3_ENABLE_MASK, HW_CH4_ENABLE_MASK ; channels 4-7

        # 

        # LABEL: Audio2_Pitches
        # INCLUDE "audio/notes.asm"


