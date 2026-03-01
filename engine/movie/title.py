class Z80_engine_movie_title:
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
        # LABEL: CopyDebugName
        self.BC = 0xNAME_LENGT
        # Jump to CopyData
        # 

        # LABEL: PrepareTitleScreen:
        # 	; These debug names are already copied later in PrepareOakSpeech.

        # 	; Removing the unused copies below has no apparent impact.

        # 	; CopyDebugName can also be safely deleted afterwards.

        self.HL = DebugNewGamePlayerName
        self.DE = wPlayerName
        # self.CopyDebugName()
        self.HL = DebugNewGameRivalName
        self.DE = wRivalName
        # self.CopyDebugName()
        self.A = 0
        # 	ldh [hWY], a

        # 	ld [wLetterPrintingDelayFlags], a

        self.HL = wStatusFlags6
        # 	ld [hli], a

        # 	ASSERT wStatusFlags6 + 1 == wStatusFlags7

        # 	ld [hli], a

        # 	ASSERT wStatusFlags7 + 1 == wElite4Flags

        # 	ld [hl], a

        self.A = BANK(Music_TitleScreen)
        # 	ld [wAudioROMBank], a

        # 	ld [wAudioSavedROMBank], a

        # 

        # LABEL: DisplayTitleScreen
        # self.GBPalWhiteOut()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = 0
        # 	ldh [hTileAnimations], a

        # 	ldh [hSCX], a

        self.A = 0x40
        # 	ldh [hSCY], a

        self.A = 0x90
        # 	ldh [hWY], a

        # self.ClearScreen()
        # self.DisableLCD()
        # self.LoadFontTilePatterns()
        self.HL = NintendoCopyrightLogoGraphics
        self.DE = vTitleLogo2 tile 16
        self.BC = 5 tiles
        self.A = BANK(NintendoCopyrightLogoGraphics)
        # self.FarCopyData2()
        self.HL = GameFreakLogoGraphics
        self.DE = vTitleLogo2 tile (16 + 5)
        self.BC = 9 tiles
        self.A = BANK(GameFreakLogoGraphics)
        # self.FarCopyData2()
        self.HL = PokemonLogoGraphics
        self.DE = vTitleLogo
        self.BC = 0x60 tiles
        self.A = BANK(PokemonLogoGraphics)
        # self.FarCopyData2()  #  first chunk
        self.HL = PokemonLogoGraphics tile $60
        self.DE = vTitleLogo2
        self.BC = 0x10 tiles
        self.A = BANK(PokemonLogoGraphics)
        # self.FarCopyData2()  #  second chunk
        self.HL = Version_GFX
        self.DE = vChars2 tile $60 + (10 tiles - (Version_GFXEnd - Version_GFX) * 2) / 2
        self.BC = Version_GFXEnd - Version_GFX
        self.A = BANK(Version_GFX)
        # self.FarCopyDataDouble()
        # self.ClearBothBGMaps()
        # 

        # ; place tiles for pokemon logo (except for the last row)

        # 	hlcoord 2, 1

        self.A = 0x80
        self.DE = 0xSCREEN_WIDT
        self.C = 6
        # .pokemonLogoTileLoop

        self.B = 0x10
        # Stack operation: push hl
        # .pokemonLogoTileRowLoop ; place tiles for one row

        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .pokemonLogoTileRowLoop
        # Stack operation: pop hl
        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .pokemonLogoTileLoop
        # 

        # ; place tiles for the last row of the pokemon logo

        # 	hlcoord 2, 7

        self.A = 0x31
        self.B = 0x10
        # .pokemonLogoLastTileRowLoop

        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .pokemonLogoLastTileRowLoop
        # 

        # self.DrawPlayerCharacter()
        # 

        # ; put a pokeball in the player's hand

        self.HL = wShadowOAMSprite10
        self.A = 0x74
        # 	ld [hl], a

        # 

        # ; place tiles for title screen copyright

        # 	hlcoord 2, 17

        self.DE = .tileScreenCopyrightTiles
        self.B = 0x10
        # .tileScreenCopyrightTilesLoop

        self.A = [de]
        # 	ld [hli], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .tileScreenCopyrightTilesLoop
        # 

        # Jump to .next
        # 

        # .tileScreenCopyrightTiles

        # 	db $41,$42,$43,$42,$44,$42,$45,$46,$47,$48,$49,$4A,$4B,$4C,$4D,$4E ; ©'95.'96.'98 GAME FREAK inc.

        # 

        # .next

        # self.SaveScreenTilesToBuffer2()
        # self.LoadScreenTilesFromBuffer2()
        # self.EnableLCD()
        # 

        # IF DEF(_RED)

        self.A = STARTER1  #  which Pokemon to show first on the title screen
        # ENDC

        # IF DEF(_BLUE)

        self.A = STARTER2  #  which Pokemon to show first on the title screen
        # ENDC

        # 	ld [wTitleMonSpecies], a

        # self.LoadTitleMonSprite()
        # 

        self.A = HIGH(vBGMap0 + $300)
        # self.TitleScreenCopyTileMapToVRAM()
        # self.SaveScreenTilesToBuffer1()
        self.A = 0x40
        # 	ldh [hWY], a

        # self.LoadScreenTilesFromBuffer2()
        self.A = HIGH(vBGMap0)
        # self.TitleScreenCopyTileMapToVRAM()
        self.B = SET_PAL_TITLE_SCREEN
        # self.RunPaletteCommand()
        # self.GBPalNormal()
        self.A = %11100100
        # 	ldh [rOBP0], a

        # 

        # ; make pokemon logo bounce up and down

        self.BC = hSCY  #  background scroll Y
        self.HL = .TitleScreenPokemonLogoYScrolls
        # .bouncePokemonLogoLoop

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .finishedBouncingPokemonLogo
        self.D = self.A
        # Compare A with -3
        # Jump to nz, .skipPlayingSound
        self.A = 0xSFX_INTRO_CRAS
        # self.PlaySound()
        # .skipPlayingSound

        self.A = [hli]
        self.E = self.A
        # self..ScrollTitleScreenPokemonLogo()
        # Jump to .bouncePokemonLogoLoop
        # 

        # LABEL: .TitleScreenPokemonLogoYScrolls
        # ; Controls the bouncing effect of the Pokemon logo on the title screen

        # 	db -4,16  ; y scroll amount, number of times to scroll

        # 	db 3,4

        # 	db -3,4

        # 	db 2,2

        # 	db -2,2

        # 	db 1,2

        # 	db -1,2

        # 	db 0      ; terminate list with 0

        # 

        # LABEL: .ScrollTitleScreenPokemonLogo
        # ; Scrolls the Pokemon logo on the title screen to create the bouncing effect

        # ; Scrolls d pixels e times

        # self.DelayFrame()
        self.A = [bc]  #  background scroll Y
        # 	add d

        # 	ld [bc], a

        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .ScrollTitleScreenPokemonLogo
        return
        # 

        # .finishedBouncingPokemonLogo

        # self.LoadScreenTilesFromBuffer1()
        self.C = 36
        # self.DelayFrames()
        self.A = 0xSFX_INTRO_WHOOS
        # self.PlaySound()
        # 

        # ; scroll game version in from the right

        # self.PrintGameVersionOnTitleScreen()
        self.A = SCREEN_HEIGHT_PX
        # 	ldh [hWY], a

        self.D = 144
        # .scrollTitleScreenGameVersionLoop

        self.H = self.D
        self.L = 64
        # self.ScrollTitleScreenGameVersion()
        self.H = 0
        self.L = 80
        # self.ScrollTitleScreenGameVersion()
        self.A = self.D
        # 	add 4

        self.D = self.A
        self.A = self.A & self.A
        # Jump to nz, .scrollTitleScreenGameVersionLoop
        # 

        self.A = HIGH(vBGMap1)
        # self.TitleScreenCopyTileMapToVRAM()
        # self.LoadScreenTilesFromBuffer2()
        # self.PrintGameVersionOnTitleScreen()
        # self.Delay3()
        # self.WaitForSoundToFinish()
        self.A = MUSIC_TITLE_SCREEN
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.A = 0
        # 	ld [wUnusedFlag], a

        # 

        # ; Keep scrolling in new mons indefinitely until the user performs input.

        # .awaitUserInterruptionLoop

        self.C = 200
        # self.CheckForUserInterruption()
        # Jump to c, .finishedWaiting
        # self.TitleScreenScrollInMon()
        self.C = 1
        # self.CheckForUserInterruption()
        # Jump to c, .finishedWaiting
        # 	farcall TitleScreenAnimateBallIfStarterOut

        # self.TitleScreenPickNewMon()
        # Jump to .awaitUserInterruptionLoop
        # 

        # .finishedWaiting

        self.A = [wTitleMonSpecies]
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # self.GBPalWhiteOutWithDelay3()
        # self.ClearSprites()
        self.A = 0
        # 	ldh [hWY], a

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hAutoBGTransferEnabled], a

        # self.ClearScreen()
        self.A = HIGH(vBGMap0)
        # self.TitleScreenCopyTileMapToVRAM()
        self.A = HIGH(vBGMap1)
        # self.TitleScreenCopyTileMapToVRAM()
        # self.Delay3()
        # self.LoadGBPal()
        # 	ldh a, [hJoyHeld]

        self.B = self.A
        self.A = self.A & PAD_UP | PAD_SELECT | PAD_B
        # Compare A with PAD_UP | PAD_SELECT | PAD_B
        # Jump to z, .doClearSaveDialogue
        # IF DEF(_DEBUG)

        self.A = self.B
        # 	bit B_PAD_SELECT, a

        # Jump to nz, DebugMenu
        # ENDC

        # Jump to MainMenu
        # 

        # .doClearSaveDialogue

        # 	farjp DoClearSaveDialogue

        # 

        # LABEL: TitleScreenPickNewMon
        self.A = HIGH(vBGMap0)
        # self.TitleScreenCopyTileMapToVRAM()
        # 

        # .loop

        # ; Keep looping until a mon different from the current one is picked.

        # self.Random()
        self.A = self.A & $F
        self.C = self.A
        self.B = 0
        self.HL = TitleMons
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.HL = wTitleMonSpecies
        # 

        # ; Can't be the same as before.

        # Compare A with [hl]
        # Jump to z, .loop
        # 

        # 	ld [hl], a

        # self.LoadTitleMonSprite()
        # 

        self.A = 0x90
        # 	ldh [hWY], a

        self.D = 1  #  scroll out
        # 	farcall TitleScroll

        return
        # 

        # LABEL: TitleScreenScrollInMon
        self.D = 0  #  scroll in
        # 	farcall TitleScroll

        self.A = 0
        # 	ldh [hWY], a

        return
        # 

        # LABEL: ScrollTitleScreenGameVersion
        # .wait

        # 	ldh a, [rLY]

        # Compare A with l
        # Jump to nz, .wait
        # 

        self.A = self.H
        # 	ldh [rSCX], a

        # 

        # .wait2

        # 	ldh a, [rLY]

        # Compare A with h
        # Jump to z, .wait2
        return
        # 

        # LABEL: DrawPlayerCharacter
        self.HL = PlayerCharacterTitleGraphics
        self.DE = vSprites
        self.BC = PlayerCharacterTitleGraphicsEnd - PlayerCharacterTitleGraphics
        self.A = BANK(PlayerCharacterTitleGraphics)
        # self.FarCopyData2()
        # self.ClearSprites()
        self.A = 0
        # 	ld [wPlayerCharacterOAMTile], a

        self.HL = wShadowOAM
        # 	lb de, $60, $5a

        self.B = 7
        # .loop

        # Stack operation: push de
        self.C = 5
        # .innerLoop

        self.A = self.D
        # 	ld [hli], a ; Y

        self.A = self.E
        # 	ld [hli], a ; X

        # 	add 8

        self.E = self.A
        self.A = [wPlayerCharacterOAMTile]
        # 	ld [hli], a ; tile

        self.A = (self.A + 1) & 0xFF
        # 	ld [wPlayerCharacterOAMTile], a

        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        # Stack operation: pop de
        self.A = 8
        # 	add d

        self.D = self.A
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: ClearBothBGMaps
        self.HL = vBGMap0
        self.BC = 2 * TILEMAP_AREA
        self.A = " "
        # Jump to FillMemory
        # 

        # LABEL: LoadTitleMonSprite
        # 	ld [wCurPartySpecies], a

        # 	ld [wCurSpecies], a

        # 	hlcoord 5, 10

        # self.GetMonHeader()
        # Jump to LoadFrontSpriteByMonIndex
        # 

        # LABEL: TitleScreenCopyTileMapToVRAM
        # 	ldh [hAutoBGTransferDest + 1], a

        # Jump to Delay3
        # 

        # LABEL: LoadCopyrightAndTextBoxTiles
        self.A = 0
        # 	ldh [hWY], a

        # self.ClearScreen()
        # self.LoadTextBoxTilePatterns()
        # 

        # LABEL: LoadCopyrightTiles
        self.DE = NintendoCopyrightLogoGraphics
        self.HL = vChars2 tile $60
        # 	lb bc, BANK(NintendoCopyrightLogoGraphics), (GameFreakLogoGraphicsEnd - NintendoCopyrightLogoGraphics) / $10

        # self.CopyVideoData()
        # 	hlcoord 2, 7

        self.DE = CopyrightTextString
        # Jump to PlaceString
        # 

        # LABEL: CopyrightTextString
        # 	db   $60,$61,$62,$61,$63,$61,$64,$7F,$65,$66,$67,$68,$69,$6A             ; ©'95.'96.'98 Nintendo

        # 	next $60,$61,$62,$61,$63,$61,$64,$7F,$6B,$6C,$6D,$6E,$6F,$70,$71,$72     ; ©'95.'96.'98 Creatures inc.

        # 	next $60,$61,$62,$61,$63,$61,$64,$7F,$73,$74,$75,$76,$77,$78,$79,$7A,$7B ; ©'95.'96.'98 GAME FREAK inc.

        # 	db   "@"

        # 

        # INCLUDE "data/pokemon/title_mons.asm"

        # 

        # ; prints version text (red, blue)

        # LABEL: PrintGameVersionOnTitleScreen
        # 	hlcoord 7, 8

        self.DE = VersionOnTitleScreenText
        # Jump to PlaceString
        # 

        # ; these point to special tiles specifically loaded for that purpose and are not usual text

        # LABEL: VersionOnTitleScreenText
        # IF DEF(_RED)

        # 	db $60,$61,$7F,$65,$66,$67,$68,$69,"@" ; "Red Version"

        # ENDC

        # IF DEF(_BLUE)

        # 	db $61,$62,$63,$64,$65,$66,$67,$68,"@" ; "Blue Version"

        # ENDC

        # 

        # LABEL: DebugNewGamePlayerName
        # 	db "NINTEN@"

        # 

        # LABEL: DebugNewGameRivalName
        # 	db "SONY@"


