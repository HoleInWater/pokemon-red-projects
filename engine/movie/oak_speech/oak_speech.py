class Z80_engine_movie_oak_speech_oak_speech:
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
        # LABEL: PrepareOakSpeech
        self.A = [wLetterPrintingDelayFlags]
        # Stack operation: push af
        self.A = [wOptions]
        # Stack operation: push af
        # 	; Retrieve BIT_DEBUG_MODE set in DebugMenu for StartNewGameDebug.

        # 	; BUG: StartNewGame carries over BIT_ALWAYS_ON_BIKE from previous save files,

        # 	; which causes CheckForceBikeOrSurf to not return.

        # 	; To fix this in debug builds, reset BIT_ALWAYS_ON_BIKE here or in StartNewGame.

        # 	; In non-debug builds, the instructions can be removed.

        self.A = [wStatusFlags6]
        # Stack operation: push af
        self.HL = wPlayerName
        self.BC = wBoxDataEnd - wPlayerName
        self.A = 0
        # self.FillMemory()
        self.HL = wSpriteDataStart
        self.BC = wSpriteDataEnd - wSpriteDataStart
        self.A = 0
        # self.FillMemory()
        # Stack operation: pop af
        # 	ld [wStatusFlags6], a

        # Stack operation: pop af
        # 	ld [wOptions], a

        # Stack operation: pop af
        # 	ld [wLetterPrintingDelayFlags], a

        self.A = [wOptionsInitialized]
        self.A = self.A & self.A
        # self.z, InitOptions()
        # 	; These debug names are used for StartNewGameDebug.

        # 	; TestBattle uses the debug names from DebugMenu.

        # 	; A variant of this process is performed in PrepareTitleScreen.

        self.HL = DebugNewGamePlayerName
        self.DE = wPlayerName
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = DebugNewGameRivalName
        self.DE = wRivalName
        self.BC = 0xNAME_LENGT
        # Jump to CopyData
        # 

        # LABEL: OakSpeech
        self.A = SFX_STOP_ALL_MUSIC
        # self.PlaySound()
        self.A = BANK(Music_Routes2)
        self.C = self.A
        self.A = MUSIC_ROUTES2
        # self.PlayMusic()
        # self.ClearScreen()
        # self.LoadTextBoxTilePatterns()
        # self.PrepareOakSpeech()
        # 	predef InitPlayerData2

        self.HL = wNumBoxItems
        self.A = POTION
        # 	ld [wCurItem], a

        self.A = 1
        # 	ld [wItemQuantity], a

        # self.AddItemToInventory()
        self.A = [wDefaultMap]
        # 	ld [wDestinationMap], a

        # self.PrepareForSpecialWarp()
        self.A = 0
        # 	ldh [hTileAnimations], a

        self.A = [wStatusFlags6]
        # 	bit BIT_DEBUG_MODE, a

        # Jump to nz, .skipSpeech
        self.DE = ProfOakPic
        # 	lb bc, BANK(ProfOakPic), $00

        # self.IntroDisplayPicCenteredOrUpperRight()
        # self.FadeInIntroPic()
        self.HL = OakSpeechText1
        # self.PrintText()
        # self.GBFadeOutToWhite()
        # self.ClearScreen()
        self.A = NIDORINO
        # 	ld [wCurSpecies], a

        # 	ld [wCurPartySpecies], a

        # self.GetMonHeader()
        # 	hlcoord 6, 4

        # self.LoadFlippedFrontSpriteByMonIndex()
        # self.MovePicLeft()
        self.HL = OakSpeechText2
        # self.PrintText()
        # self.GBFadeOutToWhite()
        # self.ClearScreen()
        self.DE = RedPicFront
        # 	lb bc, BANK(RedPicFront), $00

        # self.IntroDisplayPicCenteredOrUpperRight()
        # self.MovePicLeft()
        self.HL = IntroducePlayerText
        # self.PrintText()
        # self.ChoosePlayerName()
        # self.GBFadeOutToWhite()
        # self.ClearScreen()
        self.DE = Rival1Pic
        # 	lb bc, BANK(Rival1Pic), $00

        # self.IntroDisplayPicCenteredOrUpperRight()
        # self.FadeInIntroPic()
        self.HL = IntroduceRivalText
        # self.PrintText()
        # self.ChooseRivalName()
        # .skipSpeech

        # self.GBFadeOutToWhite()
        # self.ClearScreen()
        self.DE = RedPicFront
        # 	lb bc, BANK(RedPicFront), $00

        # self.IntroDisplayPicCenteredOrUpperRight()
        # self.GBFadeInFromWhite()
        self.A = [wStatusFlags3]
        self.A = self.A & self.A  #  ???
        # Jump to nz, .next
        self.HL = OakSpeechText3
        # self.PrintText()
        # .next

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = SFX_SHRINK
        # self.PlaySound()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.C = 4
        # self.DelayFrames()
        self.DE = RedSprite
        self.HL = vSprites
        # 	lb bc, BANK(RedSprite), $0C

        # self.CopyVideoData()
        self.DE = ShrinkPic1
        # 	lb bc, BANK(ShrinkPic1), $00

        # self.IntroDisplayPicCenteredOrUpperRight()
        self.C = 4
        # self.DelayFrames()
        self.DE = ShrinkPic2
        # 	lb bc, BANK(ShrinkPic2), $00

        # self.IntroDisplayPicCenteredOrUpperRight()
        # self.ResetPlayerSpriteData()
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = BANK(Music_PalletTown)
        # 	ld [wAudioROMBank], a

        # 	ld [wAudioSavedROMBank], a

        self.A = 10
        # 	ld [wAudioFadeOutControl], a

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.C = 20
        # self.DelayFrames()
        # 	hlcoord 6, 5

        self.B = 7
        self.C = 7
        # self.ClearScreenArea()
        # self.LoadTextBoxTilePatterns()
        self.A = 1
        # 	ld [wUpdateSpritesEnabled], a

        self.C = 50
        # self.DelayFrames()
        # self.GBFadeOutToWhite()
        # Jump to ClearScreen
        # LABEL: OakSpeechText1
        # 	text_far _OakSpeechText1

        # 	text_end

        # LABEL: OakSpeechText2
        # 	text_far _OakSpeechText2A

        # 	; BUG: The cry played does not match the sprite displayed.

        # 	sound_cry_nidorina

        # 	text_far _OakSpeechText2B

        # 	text_end

        # LABEL: IntroducePlayerText
        # 	text_far _IntroducePlayerText

        # 	text_end

        # LABEL: IntroduceRivalText
        # 	text_far _IntroduceRivalText

        # 	text_end

        # LABEL: OakSpeechText3
        # 	text_far _OakSpeechText3

        # 	text_end

        # 

        # LABEL: FadeInIntroPic
        self.HL = IntroFadePalettes
        self.B = 6
        # .next

        self.A = [hli]
        # 	ldh [rBGP], a

        self.C = 10
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .next
        return
        # 

        # LABEL: IntroFadePalettes
        # 	dc 1, 1, 1, 0

        # 	dc 2, 2, 2, 0

        # 	dc 3, 3, 3, 0

        # 	dc 3, 3, 2, 0

        # 	dc 3, 3, 1, 0

        # 	dc 3, 2, 1, 0

        # 

        # LABEL: MovePicLeft
        self.A = 119
        # 	ldh [rWX], a

        # self.DelayFrame()
        # 

        self.A = %11100100
        # 	ldh [rBGP], a

        # .next

        # self.DelayFrame()
        # 	ldh a, [rWX]

        self.A = (self.A - 8) & 0xFF
        # Compare A with $FF
        # 	ret z

        # 	ldh [rWX], a

        # Jump to .next
        # 

        # LABEL: DisplayPicCenteredOrUpperRight
        # self.GetPredefRegisters()
        # LABEL: IntroDisplayPicCenteredOrUpperRight
        # ; b = bank

        # ; de = address of compressed pic

        # ; c: 0 = centred, non-zero = upper-right

        # Stack operation: push bc
        self.A = self.B
        # self.UncompressSpriteFromDE()
        self.HL = sSpriteBuffer1
        self.DE = sSpriteBuffer0
        self.BC = 0x310
        # self.CopyData()
        self.DE = vFrontPic
        # self.InterlaceMergeSpriteBuffers()
        # Stack operation: pop bc
        self.A = self.C
        self.A = self.A & self.A
        # 	hlcoord 15, 1

        # Jump to nz, .next
        # 	hlcoord 6, 4

        # .next

        self.A = 0
        # 	ldh [hStartTileID], a

        # 	predef_jump CopyUncompressedPicToTilemap


