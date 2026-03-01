class Z80_engine_movie_intro:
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
        # 	const_def -1

        # 	const MOVE_NIDORINO_RIGHT

        # 	const MOVE_GENGAR_RIGHT

        # 	const MOVE_GENGAR_LEFT

        # 

        # DEF ANIMATION_END EQU 80

        # 

        # LABEL: PlayIntro
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hAutoBGTransferEnabled], a

        # self.PlayShootingStar()
        # self.PlayIntroScene()
        # self.GBFadeOutToWhite()
        self.A = 0
        # 	ldh [hSCX], a

        # 	ldh [hAutoBGTransferEnabled], a

        # self.ClearSprites()
        # self.DelayFrame()
        return
        # 

        # LABEL: PlayIntroScene
        self.B = SET_PAL_NIDORINO_INTRO
        # self.RunPaletteCommand()
        # 	ldpal a, SHADE_BLACK, SHADE_DARK, SHADE_LIGHT, SHADE_WHITE

        # 	ldh [rBGP], a

        # 	ldh [rOBP0], a

        # 	ldh [rOBP1], a

        self.A = 0
        # 	ldh [hSCX], a

        self.B = TILEMAP_GENGAR_INTRO_1
        # self.IntroCopyTiles()
        self.A = 0
        # 	ld [wBaseCoordX], a

        self.A = 80
        # 	ld [wBaseCoordY], a

        # 	lb bc, 6, 6

        # self.InitIntroNidorinoOAM()
        # 	lb de, 80 / 2, MOVE_NIDORINO_RIGHT

        # self.IntroMoveMon()
        # 	ret c

        # 

        # ; hip

        self.A = SFX_INTRO_HIP
        # self.PlaySound()
        self.A = 0
        # 	ld [wIntroNidorinoBaseTile], a

        self.DE = IntroNidorinoAnimation1
        # self.AnimateIntroNidorino()
        # ; hop

        self.A = SFX_INTRO_HOP
        # self.PlaySound()
        self.DE = IntroNidorinoAnimation2
        # self.AnimateIntroNidorino()
        self.C = 10
        # self.CheckForUserInterruption()
        # 	ret c

        # 

        # ; hip

        self.A = SFX_INTRO_HIP
        # self.PlaySound()
        self.DE = IntroNidorinoAnimation1
        # self.AnimateIntroNidorino()
        # ; hop

        self.A = SFX_INTRO_HOP
        # self.PlaySound()
        self.DE = IntroNidorinoAnimation2
        # self.AnimateIntroNidorino()
        self.C = 30
        # self.CheckForUserInterruption()
        # 	ret c

        # 

        # ; raise

        self.B = TILEMAP_GENGAR_INTRO_2
        # self.IntroCopyTiles()
        self.A = SFX_INTRO_RAISE
        # self.PlaySound()
        # 	lb de, 8 / 2, MOVE_GENGAR_LEFT

        # self.IntroMoveMon()
        self.C = 30
        # self.CheckForUserInterruption()
        # 	ret c

        # 

        # ; slash

        self.B = TILEMAP_GENGAR_INTRO_3
        # self.IntroCopyTiles()
        self.A = 0xSFX_INTRO_CRAS
        # self.PlaySound()
        # 	lb de, 16 / 2, MOVE_GENGAR_RIGHT

        # self.IntroMoveMon()
        # ; hip

        self.A = SFX_INTRO_HIP
        # self.PlaySound()
        self.A = (FightIntroFrontMon2 - FightIntroFrontMon) / TILE_SIZE
        # 	ld [wIntroNidorinoBaseTile], a

        self.DE = IntroNidorinoAnimation3
        # self.AnimateIntroNidorino()
        self.C = 30
        # self.CheckForUserInterruption()
        # 	ret c

        # 

        # 	lb de, 8 / 2, MOVE_GENGAR_LEFT

        # self.IntroMoveMon()
        self.B = TILEMAP_GENGAR_INTRO_1
        # self.IntroCopyTiles()
        self.C = 60
        # self.CheckForUserInterruption()
        # 	ret c

        # 

        # ; hip

        self.A = SFX_INTRO_HIP
        # self.PlaySound()
        self.A = 0
        # 	ld [wIntroNidorinoBaseTile], a

        self.DE = IntroNidorinoAnimation4
        # self.AnimateIntroNidorino()
        # ; hop

        self.A = SFX_INTRO_HOP
        # self.PlaySound()
        self.DE = IntroNidorinoAnimation5
        # self.AnimateIntroNidorino()
        self.C = 20
        # self.CheckForUserInterruption()
        # 	ret c

        # 

        self.A = (FightIntroFrontMon2 - FightIntroFrontMon) / TILE_SIZE
        # 	ld [wIntroNidorinoBaseTile], a

        self.DE = IntroNidorinoAnimation6
        # self.AnimateIntroNidorino()
        self.C = 30
        # self.CheckForUserInterruption()
        # 	ret c

        # 

        # ; lunge

        self.A = SFX_INTRO_LUNGE
        # self.PlaySound()
        self.A = (FightIntroFrontMon3 - FightIntroFrontMon) / TILE_SIZE
        # 	ld [wIntroNidorinoBaseTile], a

        self.DE = IntroNidorinoAnimation7
        # Jump to AnimateIntroNidorino
        # 

        # LABEL: AnimateIntroNidorino
        self.A = [de]
        # Compare A with ANIMATION_END
        # 	ret z

        # 	ld [wBaseCoordY], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ld [wBaseCoordX], a

        # Stack operation: push de
        self.C = 6 * 6
        # self.UpdateIntroNidorinoOAM()
        self.C = 5
        # self.DelayFrames()
        # Stack operation: pop de
        self.DE = (self.DE + 1) & 0xFF
        # Jump to AnimateIntroNidorino
        # 

        # LABEL: UpdateIntroNidorinoOAM
        self.HL = wShadowOAM
        self.A = [wIntroNidorinoBaseTile]
        self.D = self.A
        # .loop

        self.A = [wBaseCoordY]
        # 	add [hl]

        # 	ld [hli], a ; Y

        self.A = [wBaseCoordX]
        # 	add [hl]

        # 	ld [hli], a ; X

        self.A = self.D
        # 	ld [hli], a ; tile

        self.HL = (self.HL + 1) & 0xFF
        self.D = (self.D + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: InitIntroNidorinoOAM
        self.HL = wShadowOAM
        self.D = 0
        # .loop

        # Stack operation: push bc
        self.A = [wBaseCoordY]
        self.E = self.A
        # .innerLoop

        self.A = self.E
        # 	add 8

        self.E = self.A
        # 	ld [hli], a ; Y

        self.A = [wBaseCoordX]
        # 	ld [hli], a ; X

        self.A = self.D
        # 	ld [hli], a ; tile

        self.A = OAM_PRIO
        # 	ld [hli], a ; attributes

        self.D = (self.D + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        self.A = [wBaseCoordX]
        # 	add 8

        # 	ld [wBaseCoordX], a

        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: IntroClearScreen
        self.HL = vBGMap1
        self.BC = TILEMAP_WIDTH * SCREEN_HEIGHT
        # Jump to IntroClearCommon
        # 

        # LABEL: IntroClearMiddleOfScreen
        # ; clear the area of the tile map between the black bars on the top and bottom

        # 	hlcoord 0, 4

        self.BC = SCREEN_WIDTH * 10
        # 

        # LABEL: IntroClearCommon
        # 	ld [hl], 0

        self.HL = (self.HL + 1) & 0xFF
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, IntroClearCommon
        return
        # 

        # LABEL: IntroPlaceBlackTiles
        self.A = 1
        # .loop

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: IntroMoveMon
        # ; d = number of times to move the mon (2 pixels each time)

        self.A = self.E
        # Compare A with MOVE_NIDORINO_RIGHT
        # Jump to z, .moveNidorinoRight
        # Compare A with MOVE_GENGAR_LEFT
        # Jump to z, .moveGengarLeft
        # ; move Gengar right

        # 	ldh a, [hSCX]

        self.A = (self.A - 1) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to .next
        # .moveNidorinoRight

        # Stack operation: push de
        self.A = 2
        # 	ld [wBaseCoordX], a

        self.A = 0
        # 	ld [wBaseCoordY], a

        self.C = 6 * 6
        # self.UpdateIntroNidorinoOAM()
        # Stack operation: pop de
        # .moveGengarLeft

        # 	ldh a, [hSCX]

        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # .next

        # 	ldh [hSCX], a

        # Stack operation: push de
        self.C = 2
        # self.CheckForUserInterruption()
        # Stack operation: pop de
        # 	ret c

        self.D = (self.D - 1) & 0xFF
        # Jump to nz, IntroMoveMon
        return
        # 

        # LABEL: IntroCopyTiles
        # 	hlcoord 13, 7

        # 

        # LABEL: CopyTileIDsFromList_ZeroBaseTileID
        self.C = 0
        # 	predef_jump CopyTileIDsFromList

        # 

        # LABEL: PlayIntroMoveSound
        # 	predef GetIntroMoveSound

        self.A = self.B
        # Jump to PlaySound
        # 

        # LABEL: LoadIntroGraphics
        self.HL = FightIntroBackMon
        self.DE = vChars2
        self.BC = FightIntroBackMonEnd - FightIntroBackMon
        self.A = BANK(FightIntroBackMon)
        # self.FarCopyData2()
        self.HL = GameFreakIntro
        self.DE = vChars2 + (FightIntroBackMonEnd - FightIntroBackMon)
        self.BC = GameFreakIntroEnd - GameFreakIntro
        self.A = BANK(GameFreakIntro)
        # self.FarCopyData2()
        self.HL = GameFreakIntro
        self.DE = vChars1
        self.BC = GameFreakIntroEnd - GameFreakIntro
        self.A = BANK(GameFreakIntro)
        # self.FarCopyData2()
        self.HL = FightIntroFrontMon
        self.DE = vChars0
        self.BC = FightIntroFrontMonEnd - FightIntroFrontMon
        self.A = BANK(FightIntroFrontMon)
        # Jump to FarCopyData2
        # 

        # LABEL: PlayShootingStar
        self.B = SET_PAL_GAME_FREAK_INTRO
        # self.RunPaletteCommand()
        # 	farcall LoadCopyrightAndTextBoxTiles

        # 	ldpal a, SHADE_BLACK, SHADE_DARK, SHADE_LIGHT, SHADE_WHITE

        # 	ldh [rBGP], a

        self.C = 180
        # self.DelayFrames()
        # self.ClearScreen()
        # self.DisableLCD()
        self.A = 0
        # 	ld [wCurOpponent], a

        # self.IntroDrawBlackBars()
        # self.LoadIntroGraphics()
        # self.EnableLCD()
        self.HL = rLCDC
        # 	res B_LCDC_WINDOW, [hl]

        # 	set B_LCDC_BG_MAP, [hl]

        self.C = 64
        # self.DelayFrames()
        # 	farcall AnimateShootingStar

        # Stack operation: push af
        # 	; A `call LoadPresentsGraphic` here was removed in localization

        # Stack operation: pop af
        # Jump to c, .next  #  skip the delay if the user interrupted the animation
        self.C = 40
        # self.DelayFrames()
        # .next

        self.A = BANK(Music_IntroBattle)
        # 	ld [wAudioROMBank], a

        # 	ld [wAudioSavedROMBank], a

        self.A = MUSIC_INTRO_BATTLE
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # self.IntroClearMiddleOfScreen()
        # self.ClearSprites()
        # Jump to Delay3
        # 

        # LABEL: IntroDrawBlackBars
        # ; clear the screen and draw black bars on the top and bottom

        # self.IntroClearScreen()
        # 	hlcoord 0, 0

        self.C = SCREEN_WIDTH * 4
        # self.IntroPlaceBlackTiles()
        # 	hlcoord 0, 14

        self.C = SCREEN_WIDTH * 4
        # self.IntroPlaceBlackTiles()
        self.HL = vBGMap1
        self.C = TILEMAP_WIDTH * 4
        # self.IntroPlaceBlackTiles()
        # 	hlbgcoord 0, 14, vBGMap1

        self.C = TILEMAP_WIDTH * 4
        # Jump to IntroPlaceBlackTiles
        # 

        # LABEL: LoadPresentsGraphic
        # 	; This routine loaded the "PRESENTS" text graphic (tiles

        # 	; $67, $68, $69, $6A, $6B, and $6C from gamefreak_presents.2bpp)

        # 	; at coordinates (11, 7) in the Japanese versions.

        # 	; It was dummied out in the English localization.

        return
        # 

        # LABEL: IntroNidorinoAnimation0
        # 	db 0, 0

        # 	db ANIMATION_END

        # 

        # LABEL: IntroNidorinoAnimation1
        # ; This is a sequence of pixel movements for part of the Nidorino animation. This

        # ; list describes how Nidorino should hop.

        # ; First byte is y movement, second byte is x movement

        # 	db  0, 0

        # 	db -2, 2

        # 	db -1, 2

        # 	db  1, 2

        # 	db  2, 2

        # 	db ANIMATION_END

        # 

        # LABEL: IntroNidorinoAnimation2
        # ; This is a sequence of pixel movements for part of the Nidorino animation.

        # ; First byte is y movement, second byte is x movement

        # 	db  0,  0

        # 	db -2, -2

        # 	db -1, -2

        # 	db  1, -2

        # 	db  2, -2

        # 	db ANIMATION_END

        # 

        # LABEL: IntroNidorinoAnimation3
        # ; This is a sequence of pixel movements for part of the Nidorino animation.

        # ; First byte is y movement, second byte is x movement

        # 	db   0, 0

        # 	db -12, 6

        # 	db  -8, 6

        # 	db   8, 6

        # 	db  12, 6

        # 	db ANIMATION_END

        # 

        # LABEL: IntroNidorinoAnimation4
        # ; This is a sequence of pixel movements for part of the Nidorino animation.

        # ; First byte is y movement, second byte is x movement

        # 	db  0,  0

        # 	db -8, -4

        # 	db -4, -4

        # 	db  4, -4

        # 	db  8, -4

        # 	db ANIMATION_END

        # 

        # LABEL: IntroNidorinoAnimation5
        # ; This is a sequence of pixel movements for part of the Nidorino animation.

        # ; First byte is y movement, second byte is x movement

        # 	db  0, 0

        # 	db -8, 4

        # 	db -4, 4

        # 	db  4, 4

        # 	db  8, 4

        # 	db ANIMATION_END

        # 

        # LABEL: IntroNidorinoAnimation6
        # ; This is a sequence of pixel movements for part of the Nidorino animation.

        # ; First byte is y movement, second byte is x movement

        # 	db 0, 0

        # 	db 2, 0

        # 	db 2, 0

        # 	db 0, 0

        # 	db ANIMATION_END

        # 

        # LABEL: IntroNidorinoAnimation7
        # ; This is a sequence of pixel movements for part of the Nidorino animation.

        # ; First byte is y movement, second byte is x movement

        # 	db -8, -16

        # 	db -7, -14

        # 	db -6, -12

        # 	db -4, -10

        # 	db ANIMATION_END

        # 

        # LABEL: GameFreakIntro
        # 	INCBIN "gfx/splash/gamefreak_presents.2bpp"

        # 	INCBIN "gfx/splash/gamefreak_logo.2bpp"

        # 	ds 16, $00 ; blank tile

        # LABEL: GameFreakIntroEnd
        # 

        # LABEL: FightIntroBackMon
        # 	INCBIN "gfx/intro/gengar.2bpp"

        # 	ds 16, $00 ; blank tile

        # LABEL: FightIntroBackMonEnd
        # 

        # IF DEF(_RED)

        # LABEL: FightIntroFrontMon
        # 	INCBIN "gfx/intro/red_nidorino_1.2bpp"

        # LABEL: FightIntroFrontMon2
        # 	INCBIN "gfx/intro/red_nidorino_2.2bpp"

        # LABEL: FightIntroFrontMon3
        # 	INCBIN "gfx/intro/red_nidorino_3.2bpp"

        # ENDC

        # 

        # IF DEF(_BLUE)

        # LABEL: FightIntroFrontMon
        # 	INCBIN "gfx/intro/blue_jigglypuff_1.2bpp"

        # LABEL: FightIntroFrontMon2
        # 	INCBIN "gfx/intro/blue_jigglypuff_2.2bpp"

        # LABEL: FightIntroFrontMon3
        # 	INCBIN "gfx/intro/blue_jigglypuff_3.2bpp"

        # ENDC

        # 

        # LABEL: FightIntroFrontMonEnd
        # 

        # 	ds 16, $00 ; blank tile


