class Z80_engine_movie_credits:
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
        # LABEL: HallOfFamePC
        # 	farcall AnimateHallOfFame

        # self.ClearScreen()
        self.C = 100
        # self.DelayFrames()
        # self.DisableLCD()
        self.HL = vFont
        self.BC = ($80 tiles) / 2
        # self.ZeroMemory()
        self.HL = vChars2 tile $60
        self.BC = ($20 tiles) / 2
        # self.ZeroMemory()
        self.HL = vChars2 tile $7e
        self.BC = 1 tiles
        self.A = 0xff  #  solid black
        # self.FillMemory()
        # 	hlcoord 0, 0

        # self.FillFourRowsWithBlack()
        # 	hlcoord 0, 14

        # self.FillFourRowsWithBlack()
        self.A = %11000000
        # 	ldh [rBGP], a

        # self.EnableLCD()
        self.A = SFX_STOP_ALL_MUSIC
        # self.PlaySoundWaitForCurrent()
        self.C = BANK(Music_Credits)
        self.A = MUSIC_CREDITS
        # self.PlayMusic()
        self.C = 128
        # self.DelayFrames()
        self.A = 0
        # 	ld [wUnusedCreditsByte], a ; not read

        # 	ld [wNumCreditsMonsDisplayed], a

        # Jump to Credits
        # 

        # LABEL: FadeInCreditsText
        self.HL = HoFGBPalettes
        self.B = 4
        # .loop

        self.A = [hli]
        # 	ldh [rBGP], a

        self.C = 5
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: DisplayCreditsMon
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # self.SaveScreenTilesToBuffer1()
        # self.FillMiddleOfScreenWithWhite()
        # 

        # 	; display the next monster from CreditsMons

        self.HL = wNumCreditsMonsDisplayed
        self.C = [hl]  #  how many monsters have we displayed so far?
        # 	inc [hl]

        self.B = 0
        self.HL = CreditsMons
        self.HL = (self.HL + BC) & 0xFF  #  go that far in the list of monsters and get the next one
        self.A = [hl]
        # 	ld [wCurPartySpecies], a

        # 	ld [wCurSpecies], a

        # 	hlcoord 8, 6

        # self.GetMonHeader()
        # self.LoadFrontSpriteByMonIndex()
        self.HL = vBGMap0 + $c
        # self.CreditsCopyTileMapToVRAM()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # self.LoadScreenTilesFromBuffer1()
        self.HL = vBGMap0
        # self.CreditsCopyTileMapToVRAM()
        self.A = 0xA7
        # 	ldh [rWX], a

        self.HL = vBGMap1
        # self.CreditsCopyTileMapToVRAM()
        # self.FillMiddleOfScreenWithWhite()
        self.A = %11111100  #  make the mon a black silhouette
        # 	ldh [rBGP], a

        # 

        # ; scroll the mon left by one tile 7 times

        self.BC = 7
        # .scrollLoop1

        # self.ScrollCreditsMonLeft()
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .scrollLoop1
        # 

        # ; scroll the mon left by one tile 20 times

        # ; This time, we have to move the window left too in order to hide the text that

        # ; is wrapping around to the right side of the screen.

        self.C = 20
        # .scrollLoop2

        # self.ScrollCreditsMonLeft()
        # 	ldh a, [rWX]

        self.A = (self.A - 8) & 0xFF
        # 	ldh [rWX], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .scrollLoop2
        # 

        self.A = 0
        # 	ldh [hWY], a

        self.A = %11000000
        # 	ldh [rBGP], a

        return
        # 

        # INCLUDE "data/credits/credits_mons.asm"

        # 

        # LABEL: ScrollCreditsMonLeft
        self.H = self.B
        self.L = 0x20
        # self.ScrollCreditsMonLeft_SetSCX()
        self.H = 0x0
        self.L = 0x70
        # self.ScrollCreditsMonLeft_SetSCX()
        self.A = self.B
        # 	add $8

        self.B = self.A
        return
        # 

        # LABEL: ScrollCreditsMonLeft_SetSCX
        # 	ldh a, [rLY]

        # Compare A with l
        # Jump to nz, ScrollCreditsMonLeft_SetSCX
        self.A = self.H
        # 	ldh [rSCX], a

        # .loop

        # 	ldh a, [rLY]

        # Compare A with h
        # Jump to z, .loop
        return
        # 

        # LABEL: HoFGBPalettes
        # 	dc 3, 0, 0, 0

        # 	dc 3, 1, 0, 0

        # 	dc 3, 2, 0, 0

        # 	dc 3, 3, 0, 0

        # 

        # LABEL: CreditsCopyTileMapToVRAM
        self.A = self.L
        # 	ldh [hAutoBGTransferDest], a

        self.A = self.H
        # 	ldh [hAutoBGTransferDest + 1], a

        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        # Jump to Delay3
        # 

        # LABEL: ZeroMemory
        # ; zero bc bytes at hl

        # 	ld [hl], 0

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, ZeroMemory
        return
        # 

        # LABEL: FillFourRowsWithBlack
        self.BC = SCREEN_WIDTH * 4
        self.A = 0x7e
        # Jump to FillMemory
        # 

        # LABEL: FillMiddleOfScreenWithWhite
        # 	hlcoord 0, 4

        self.BC = SCREEN_WIDTH * 10
        self.A = " "
        # Jump to FillMemory
        # 

        # LABEL: Credits
        self.DE = CreditsOrder
        # Stack operation: push de
        # .nextCreditsScreen

        # Stack operation: pop de
        # 	hlcoord 9, 6

        # Stack operation: push hl
        # self.FillMiddleOfScreenWithWhite()
        # Stack operation: pop hl
        # .nextCreditsCommand

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: push de
        # Compare A with CRED_TEXT_FADE_MON
        # Jump to z, .fadeInTextAndShowMon
        # Compare A with CRED_TEXT_MON
        # Jump to z, .showTextAndShowMon
        # Compare A with CRED_TEXT_FADE
        # Jump to z, .fadeInText
        # Compare A with CRED_TEXT
        # Jump to z, .showText
        # Compare A with CRED_COPYRIGHT
        # Jump to z, .showCopyrightText
        # Compare A with CRED_THE_END
        # Jump to z, .showTheEnd
        # Stack operation: push hl
        # Stack operation: push hl
        self.HL = CreditsTextPointers
        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.E = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.D = [hl]
        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        self.C = self.A
        self.B = -1
        # Stack operation: pop hl
        self.HL = (self.HL + BC) & 0xFF
        # self.PlaceString()
        # Stack operation: pop hl
        self.BC = SCREEN_WIDTH * 2
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop de
        # Jump to .nextCreditsCommand
        # .fadeInTextAndShowMon

        # self.FadeInCreditsText()
        self.C = 90
        # Jump to .next1
        # .showTextAndShowMon

        self.C = 110
        # .next1

        # self.DelayFrames()
        # self.DisplayCreditsMon()
        # Jump to .nextCreditsScreen
        # .fadeInText

        # self.FadeInCreditsText()
        self.C = 120
        # Jump to .next2
        # .showText

        self.C = 140
        # .next2

        # self.DelayFrames()
        # Jump to .nextCreditsScreen
        # .showCopyrightText

        # Stack operation: push de
        # 	farcall LoadCopyrightTiles

        # Stack operation: pop de
        # Stack operation: pop de
        # Jump to .nextCreditsCommand
        # .showTheEnd

        self.C = 16
        # self.DelayFrames()
        # self.FillMiddleOfScreenWithWhite()
        # Stack operation: pop de
        self.DE = TheEndGfx
        self.HL = vChars2 tile $60
        # 	lb bc, BANK(TheEndGfx), (TheEndGfxEnd - TheEndGfx) / $10

        # self.CopyVideoData()
        # 	hlcoord 4, 8

        self.DE = TheEndTextString
        # self.PlaceString()
        # 	hlcoord 4, 9

        self.DE = (self.DE + 1) & 0xFF
        # self.PlaceString()
        # Jump to FadeInCreditsText
        # 

        # LABEL: TheEndTextString
        # ; "T H E  E N D"

        # 	db $60," ",$62," ",$64,"  ",$64," ",$66," ",$68,"@"

        # 	db $61," ",$63," ",$65,"  ",$65," ",$67," ",$69,"@"

        # 

        # INCLUDE "data/credits/credits_order.asm"

        # 

        # INCLUDE "data/credits/credits_text.asm"

        # 

        # LABEL: TheEndGfx
        # 	INCBIN "gfx/credits/the_end.2bpp"

        # LABEL: TheEndGfxEnd

