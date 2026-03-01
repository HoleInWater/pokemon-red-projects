class Z80_audio_low_health_alarm:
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
        # LABEL: Music_DoLowHealthAlarm:
        self.A = [wLowHealthAlarm]
        # Compare A with DISABLE_LOW_HEALTH_ALARM
        # Jump to z, .disableAlarm
        # 

        # 	bit BIT_LOW_HEALTH_ALARM, a

        # 	ret z

        # 

        self.A = self.A & LOW_HEALTH_TIMER_MASK
        # Jump to nz, .notToneHi  # if timer > 0, play low tone.
        # 

        # self..playToneHi()
        self.A = 30  # keep this tone for 30 frames.
        # Jump to .resetTimer
        # 

        # .notToneHi

        # Compare A with 20
        # Jump to nz, .noTone  # if timer == 20,
        # self..playToneLo()  # actually set the sound registers.
        # 

        # .noTone

        self.A = CRY_SFX_END
        # 	ld [wChannelSoundIDs + CHAN5], a ;disable sound channel?

        self.A = [wLowHealthAlarm]
        self.A = self.A & LOW_HEALTH_TIMER_MASK
        self.A = (self.A - 1) & 0xFF
        # 

        # .resetTimer

        # 	; reset the timer and enable flag.

        # 	set BIT_LOW_HEALTH_ALARM, a

        # 	ld [wLowHealthAlarm], a

        return
        # 

        # .disableAlarm

        self.A = 0
        # 	ld [wLowHealthAlarm], a  ;disable alarm

        # 	ld [wChannelSoundIDs + CHAN5], a  ;re-enable sound channel?

        self.DE = .toneDataSilence
        # Jump to .playTone
        # 

        # ;update the sound registers to change the frequency.

        # ;the tone set here stays until we change it.

        # .playToneHi

        self.DE = .toneDataHi
        # Jump to .playTone
        # 

        # .playToneLo

        self.DE = .toneDataLo
        # 

        # ;update sound channel 1 to play the alarm, overriding all other sounds.

        # .playTone

        self.HL = rAUD1SWEEP  # channel 1 sound register
        self.C = 0x5
        self.A = 0
        # 

        # .copyLoop

        # 	ld [hli], a

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .copyLoop
        return
        # 

        # MACRO alarm_tone

        # 	db \1 ; length

        # 	db \2 ; envelope

        # 	dw \3 ; frequency

        # ENDM

        # 

        # ;bytes to write to sound channel 1 registers for health alarm.

        # ;starting at FF11 (FF10 is always zeroed).

        # .toneDataHi

        # 	alarm_tone $A0, $E2, $8750

        # 

        # .toneDataLo

        # 	alarm_tone $B0, $E2, $86EE

        # 

        # ;written to stop the alarm

        # .toneDataSilence

        # 	alarm_tone $00, $00, $8000


