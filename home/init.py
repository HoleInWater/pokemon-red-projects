class Z80_home_init:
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
        # LABEL: SoftReset:
        # self.StopAllSounds()
        # self.GBPalWhiteOut()
        self.C = 32
        # self.DelayFrames()
        # 	; fallthrough

        # 

        # LABEL: Init:
        # ;  Program init.

        # 	di

        # 

        self.A = 0
        # 	ldh [rIF], a

        # 	ldh [rIE], a

        # 	ldh [rSCX], a

        # 	ldh [rSCY], a

        # 	ldh [rSB], a

        # 	ldh [rSC], a

        # 	ldh [rWX], a

        # 	ldh [rWY], a

        # 	ldh [rTMA], a

        # 	ldh [rTAC], a

        # 	ldh [rBGP], a

        # 	ldh [rOBP0], a

        # 	ldh [rOBP1], a

        # 

        self.A = LCDC_ON
        # 	ldh [rLCDC], a

        # self.DisableLCD()
        # 

        self.SP = wStack
        # 

        self.HL = STARTOF(WRAM0)
        self.BC = SIZEOF(WRAM0)
        # .loop

        # 	ld [hl], 0

        self.HL = (self.HL + 1) & 0xFF
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, .loop
        # 

        # self.ClearVram()
        # 

        self.HL = STARTOF(HRAM)
        self.BC = SIZEOF(HRAM)
        # self.FillMemory()
        # 

        # self.ClearSprites()
        # 

        self.A = BANK(WriteDMACodeToHRAM)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.WriteDMACodeToHRAM()
        # 

        self.A = 0
        # 	ldh [hTileAnimations], a

        # 	ldh [rSTAT], a

        # 	ldh [hSCX], a

        # 	ldh [hSCY], a

        # 	ldh [rIF], a

        self.A = IE_VBLANK | IE_TIMER | IE_SERIAL
        # 	ldh [rIE], a

        # 

        self.A = 144  #  move the window off-screen
        # 	ldh [hWY], a

        # 	ldh [rWY], a

        self.A = 7
        # 	ldh [rWX], a

        # 

        self.A = CONNECTION_NOT_ESTABLISHED
        # 	ldh [hSerialConnectionStatus], a

        # 

        self.H = HIGH(vBGMap0)
        # self.ClearBgMap()
        self.H = HIGH(vBGMap1)
        # self.ClearBgMap()
        # 

        self.A = LCDC_DEFAULT
        # 	ldh [rLCDC], a

        self.A = 16
        # 	ldh [hSoftReset], a

        # self.StopAllSounds()
        # 

        # 	ei

        # 

        # 	predef LoadSGB

        # 

        self.A = BANK(SFX_Shooting_Star)
        # 	ld [wAudioROMBank], a

        # 	ld [wAudioSavedROMBank], a

        self.A = HIGH(vBGMap1)
        # 	ldh [hAutoBGTransferDest + 1], a

        self.A = 0
        # 	ldh [hAutoBGTransferDest], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wUpdateSpritesEnabled], a

        # 

        # 	predef PlayIntro

        # 

        # self.DisableLCD()
        # self.ClearVram()
        # self.GBPalNormal()
        # self.ClearSprites()
        self.A = LCDC_DEFAULT
        # 	ldh [rLCDC], a

        # 

        # Jump to PrepareTitleScreen
        # 

        # LABEL: ClearVram:
        self.HL = STARTOF(VRAM)
        self.BC = SIZEOF(VRAM)
        self.A = 0
        # Jump to FillMemory
        # 

        # 

        # LABEL: StopAllSounds:
        self.A = BANK("Audio Engine 1")
        # 	ld [wAudioROMBank], a

        # 	ld [wAudioSavedROMBank], a

        self.A = 0
        # 	ld [wAudioFadeOutControl], a

        # 	ld [wNewSoundID], a

        # 	ld [wLastMusicSoundID], a

        self.A = (self.A - 1) & 0xFF
        # Jump to PlaySound

