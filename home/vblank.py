class Z80_home_vblank:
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
        # LABEL: VBlank:
        # 

        # Stack operation: push af
        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        # 

        # 	ldh a, [hLoadedROMBank]

        # 	ld [wVBlankSavedROMBank], a

        # 

        # 	ldh a, [hSCX]

        # 	ldh [rSCX], a

        # 	ldh a, [hSCY]

        # 	ldh [rSCY], a

        # 

        self.A = [wDisableVBlankWYUpdate]
        self.A = self.A & self.A
        # Jump to nz, .ok
        # 	ldh a, [hWY]

        # 	ldh [rWY], a

        # .ok

        # 

        # self.AutoBgMapTransfer()
        # self.VBlankCopyBgMap()
        # self.RedrawRowOrColumn()
        # self.VBlankCopy()
        # self.VBlankCopyDouble()
        # self.UpdateMovingBgTiles()
        # self.hDMARoutine()
        self.A = BANK(PrepareOAMData)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.PrepareOAMData()
        # 

        # 	; VBlank-sensitive operations end.

        # 

        # self.Random()
        # 

        # 	ldh a, [hVBlankOccurred]

        self.A = self.A & self.A
        # Jump to z, .skipZeroing
        self.A = 0
        # 	ldh [hVBlankOccurred], a

        # 

        # .skipZeroing

        # 	ldh a, [hFrameCounter]

        self.A = self.A & self.A
        # Jump to z, .skipDec
        self.A = (self.A - 1) & 0xFF
        # 	ldh [hFrameCounter], a

        # 

        # .skipDec

        # self.FadeOutAudio()
        # 

        self.A = [wAudioROMBank]  #  music ROM bank
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # 

        # Compare A with BANK(Audio1_UpdateMusic)
        # Jump to nz, .checkForAudio2
        # .audio1

        # self.Audio1_UpdateMusic()
        # Jump to .afterMusic
        # .checkForAudio2

        # Compare A with BANK(Audio2_UpdateMusic)
        # Jump to nz, .audio3
        # .audio2

        # self.Music_DoLowHealthAlarm()
        # self.Audio2_UpdateMusic()
        # Jump to .afterMusic
        # .audio3

        # self.Audio3_UpdateMusic()
        # .afterMusic

        # 

        # 	farcall TrackPlayTime ; keep track of time played

        # 

        # 	ldh a, [hDisableJoypadPolling]

        self.A = self.A & self.A
        # self.z, ReadJoypad()
        # 

        self.A = [wVBlankSavedROMBank]
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # 

        # Stack operation: pop hl
        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: pop af
        # 	reti

        # 

        # 

        # LABEL: DelayFrame:
        # ; Wait for the next vblank interrupt.

        # ; As a bonus, this saves battery.

        # 

        # DEF NOT_VBLANKED EQU 1

        # 

        self.A = NOT_VBLANKED
        # 	ldh [hVBlankOccurred], a

        # .halt

        # 	halt

        # 	ldh a, [hVBlankOccurred]

        self.A = self.A & self.A
        # Jump to nz, .halt
        return

