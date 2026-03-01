class Z80_engine_movie_hall_of_fame:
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
        # LABEL: AnimateHallOfFame
        # self.HoFFadeOutScreenAndMusic()
        # self.ClearScreen()
        self.C = 100
        # self.DelayFrames()
        # self.LoadFontTilePatterns()
        # self.LoadTextBoxTilePatterns()
        # self.DisableLCD()
        self.HL = vBGMap0
        self.BC = 2 * TILEMAP_AREA
        self.A = " "
        # self.FillMemory()
        # self.EnableLCD()
        self.HL = rLCDC
        # 	set B_LCDC_BG_MAP, [hl]

        self.A = 0
        self.HL = wHallOfFame
        self.BC = HOF_TEAM
        # self.FillMemory()
        self.A = 0
        # 	ld [wUpdateSpritesEnabled], a

        # 	ldh [hTileAnimations], a

        # 	ld [wSpriteFlipped], a

        # 	ld [wLetterPrintingDelayFlags], a ; no delay

        # 	ld [wHoFMonOrPlayer], a ; mon

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hAutoBGTransferEnabled], a

        self.HL = wNumHoFTeams
        self.A = [hl]
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .skipInc  #  don't wrap around to 0
        # 	inc [hl]

        # .skipInc

        self.A = 0x90
        # 	ldh [hWY], a

        self.C = BANK(Music_HallOfFame)
        self.A = MUSIC_HALL_OF_FAME
        # self.PlayMusic()
        self.HL = wPartySpecies
        self.C = 0xff
        # .partyMonLoop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .doneShowingParty
        self.C = (self.C + 1) & 0xFF
        # Stack operation: push hl
        # Stack operation: push bc
        # 	ld [wHoFMonSpecies], a

        self.A = self.C
        # 	ld [wHoFPartyMonIndex], a

        self.HL = wPartyMon1Level
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.A = [hl]
        # 	ld [wHoFMonLevel], a

        # self.HoFShowMonOrPlayer()
        # self.HoFDisplayAndRecordMonInfo()
        self.C = 80
        # self.DelayFrames()
        # 	hlcoord 2, 13

        self.B = 3
        self.C = 14
        # self.TextBoxBorder()
        # 	hlcoord 4, 15

        self.DE = HallOfFameText
        # self.PlaceString()
        self.C = 180
        # self.DelayFrames()
        # self.GBFadeOutToWhite()
        # Stack operation: pop bc
        # Stack operation: pop hl
        # Jump to .partyMonLoop
        # .doneShowingParty

        self.A = self.C
        self.A = (self.A + 1) & 0xFF
        self.HL = wHallOfFame
        self.BC = HOF_MON
        # self.AddNTimes()
        # 	ld [hl], $ff

        # self.SaveHallOfFameTeams()
        self.A = 0
        # 	ld [wHoFMonSpecies], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wHoFMonOrPlayer], a ; player

        # self.HoFShowMonOrPlayer()
        # self.HoFDisplayPlayerStats()
        # self.HoFFadeOutScreenAndMusic()
        self.A = 0
        # 	ldh [hWY], a

        self.HL = rLCDC
        # 	res B_LCDC_BG_MAP, [hl]

        return
        # 

        # LABEL: HallOfFameText
        # 	db "HALL OF FAME@"

        # 

        # LABEL: HoFShowMonOrPlayer
        # self.ClearScreen()
        self.A = 0xd0
        # 	ldh [hSCY], a

        self.A = 0xc0
        # 	ldh [hSCX], a

        self.A = [wHoFMonSpecies]
        # 	ld [wCurPartySpecies], a

        # 	ld [wCurSpecies], a

        # 	ld [wBattleMonSpecies2], a

        # 	ld [wWholeScreenPaletteMonSpecies], a

        self.A = [wHoFMonOrPlayer]
        self.A = self.A & self.A
        # Jump to z, .showMon
        # ; show player

        # self.HoFLoadPlayerPics()
        # Jump to .next1
        # .showMon

        # 	hlcoord 12, 5

        # self.GetMonHeader()
        # self.LoadFrontSpriteByMonIndex()
        # 	predef LoadMonBackPic

        # .next1

        self.B = SET_PAL_POKEMON_WHOLE_SCREEN
        self.C = 0
        # self.RunPaletteCommand()
        self.A = %11100100
        # 	ldh [rBGP], a

        self.C = 0x31  #  back pic
        # self.HoFLoadMonPlayerPicTileIDs()
        self.D = 0xa0
        self.E = 4
        self.A = [wOnSGB]
        self.A = self.A & self.A
        # Jump to z, .next2
        # 	sla e ; scroll more slowly on SGB

        # .next2

        # self..ScrollPic()  #  scroll back pic left
        self.A = 0
        # 	ldh [hSCY], a

        self.C = self.A  #  front pic
        # self.HoFLoadMonPlayerPicTileIDs()
        self.D = 0
        self.E = -4
        # ; scroll front pic right

        # 

        # .ScrollPic

        # self.DelayFrame()
        # 	ldh a, [hSCX]

        # 	add e

        # 	ldh [hSCX], a

        # Compare A with d
        # Jump to nz, .ScrollPic
        return
        # 

        # LABEL: HoFDisplayAndRecordMonInfo
        self.A = [wHoFPartyMonIndex]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        # self.HoFDisplayMonInfo()
        # Jump to HoFRecordMonInfo
        # 

        # LABEL: HoFDisplayMonInfo
        # 	hlcoord 0, 2

        self.B = 9
        self.C = 10
        # self.TextBoxBorder()
        # 	hlcoord 2, 6

        self.DE = HoFMonInfoText
        # self.PlaceString()
        # 	hlcoord 1, 4

        self.DE = wNameBuffer
        # self.PlaceString()
        self.A = [wHoFMonLevel]
        # 	hlcoord 8, 7

        # self.PrintLevelCommon()
        self.A = [wHoFMonSpecies]
        # 	ld [wCurSpecies], a

        # 	hlcoord 3, 9

        # 	predef PrintMonType

        self.A = [wHoFMonSpecies]
        # Jump to PlayCry
        # 

        # LABEL: HoFMonInfoText
        # 	db   "LEVEL/"

        # 	next "TYPE1/"

        # 	next "TYPE2/@"

        # 

        # LABEL: HoFLoadPlayerPics
        self.DE = RedPicFront
        self.A = BANK(RedPicFront)
        # self.UncompressSpriteFromDE()
        self.HL = sSpriteBuffer1
        self.DE = sSpriteBuffer0
        self.BC = 0x310
        # self.CopyData()
        self.DE = vFrontPic
        # self.InterlaceMergeSpriteBuffers()
        self.DE = RedPicBack
        self.A = BANK(RedPicBack)
        # self.UncompressSpriteFromDE()
        # 	predef ScaleSpriteByTwo

        self.DE = vBackPic
        # self.InterlaceMergeSpriteBuffers()
        self.C = 0x1
        # 

        # LABEL: HoFLoadMonPlayerPicTileIDs
        # ; c = base tile ID

        self.B = TILEMAP_MON_PIC
        # 	hlcoord 12, 5

        # 	predef_jump CopyTileIDsFromList

        # 

        # LABEL: HoFDisplayPlayerStats
        # 	SetEvent EVENT_HALL_OF_FAME_DEX_RATING

        # 	predef DisplayDexRating

        # 	hlcoord 0, 4

        self.B = 6
        self.C = 10
        # self.TextBoxBorder()
        # 	hlcoord 5, 0

        self.B = 2
        self.C = 9
        # self.TextBoxBorder()
        # 	hlcoord 7, 2

        self.DE = wPlayerName
        # self.PlaceString()
        # 	hlcoord 1, 6

        self.DE = HoFPlayTimeText
        # self.PlaceString()
        # 	hlcoord 5, 7

        self.DE = wPlayTimeHours
        # 	lb bc, 1, 3

        # self.PrintNumber()
        # 	ld [hl], $6d

        self.HL = (self.HL + 1) & 0xFF
        self.DE = wPlayTimeMinutes
        # 	lb bc, LEADING_ZEROES | 1, 2

        # self.PrintNumber()
        # 	hlcoord 1, 9

        self.DE = HoFMoneyText
        # self.PlaceString()
        # 	hlcoord 4, 10

        self.DE = wPlayerMoney
        self.C = 3 | LEADING_ZEROES | MONEY_SIGN
        # self.PrintBCDNumber()
        self.HL = DexSeenOwnedText
        # self.HoFPrintTextAndDelay()
        self.HL = DexRatingText
        # self.HoFPrintTextAndDelay()
        self.HL = wDexRatingText
        # 

        # LABEL: HoFPrintTextAndDelay
        # self.PrintText()
        self.C = 120
        # Jump to DelayFrames
        # 

        # LABEL: HoFPlayTimeText
        # 	db "PLAY TIME@"

        # 

        # LABEL: HoFMoneyText
        # 	db "MONEY@"

        # 

        # LABEL: DexSeenOwnedText
        # 	text_far _DexSeenOwnedText

        # 	text_end

        # 

        # LABEL: DexRatingText
        # 	text_far _DexRatingText

        # 	text_end

        # 

        # LABEL: HoFRecordMonInfo
        self.HL = wHallOfFame
        self.BC = HOF_MON
        self.A = [wHoFPartyMonIndex]
        # self.AddNTimes()
        self.A = [wHoFMonSpecies]
        # 	ld [hli], a

        self.A = [wHoFMonLevel]
        # 	ld [hli], a

        self.E = self.L
        self.D = self.H
        self.HL = wNameBuffer
        self.BC = 0xNAME_LENGT
        # Jump to CopyData
        # 

        # LABEL: HoFFadeOutScreenAndMusic
        self.A = 10
        # 	ld [wAudioFadeOutCounterReloadValue], a

        # 	ld [wAudioFadeOutCounter], a

        self.A = 0xff
        # 	ld [wAudioFadeOutControl], a

        # Jump to GBFadeOutToWhite

