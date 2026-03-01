class Z80_engine_pokemon_status_screen:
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
        # LABEL: DrawHP
        # ; Draws the HP bar in the stats screen

        # self.GetPredefRegisters()
        self.A = 0x1
        # Jump to DrawHP_
        # 

        # LABEL: DrawHP2
        # ; Draws the HP bar in the party screen

        # self.GetPredefRegisters()
        self.A = 0x2
        # 

        # LABEL: DrawHP_
        # 	ld [wHPBarType], a

        # Stack operation: push hl
        self.A = [wLoadedMonHP]
        self.B = self.A
        self.A = [wLoadedMonHP + 1]
        self.C = self.A
        self.A = self.A | self.B
        # Jump to nz, .nonzeroHP
        self.A = 0
        self.C = self.A
        self.E = self.A
        self.A = 0x6
        self.D = self.A
        # Jump to .drawHPBarAndPrintFraction
        # .nonzeroHP

        self.A = [wLoadedMonMaxHP]
        self.D = self.A
        self.A = [wLoadedMonMaxHP + 1]
        self.E = self.A
        # 	predef HPBarLength

        self.A = 0x6
        self.D = self.A
        self.C = self.A
        # .drawHPBarAndPrintFraction

        # Stack operation: pop hl
        # Stack operation: push de
        # Stack operation: push hl
        # Stack operation: push hl
        # self.DrawHPBar()
        # Stack operation: pop hl
        # 	ldh a, [hUILayoutFlags]

        # 	bit BIT_PARTY_MENU_HP_BAR, a

        # Jump to z, .printFractionBelowBar
        self.BC = 0x9  #  right of bar
        # Jump to .printFraction
        # .printFractionBelowBar

        self.BC = SCREEN_WIDTH + 1  #  below bar
        # .printFraction

        self.HL = (self.HL + BC) & 0xFF
        self.DE = wLoadedMonHP
        # 	lb bc, 2, 3

        # self.PrintNumber()
        self.A = "/"
        # 	ld [hli], a

        self.DE = wLoadedMonMaxHP
        # 	lb bc, 2, 3

        # self.PrintNumber()
        # Stack operation: pop hl
        # Stack operation: pop de
        return
        # 

        # 

        # ; Predef 0x37

        # LABEL: StatusScreen
        # self.LoadMonData()
        self.A = [wMonDataLocation]
        # Compare A with BOX_DATA
        # Jump to c, .DontRecalculate
        # ; mon is in a box or daycare

        self.A = [wLoadedMonBoxLevel]
        # 	ld [wLoadedMonLevel], a

        # 	ld [wCurEnemyLevel], a

        self.HL = wLoadedMonHPExp - 1
        self.DE = wLoadedMonStats
        self.B = 0x1
        # self.CalcStats()  #  Recalculate stats
        # .DontRecalculate

        self.HL = wStatusFlags2
        # 	set BIT_NO_AUDIO_FADE_OUT, [hl]

        self.A = 0x33
        # 	ldh [rAUDVOL], a ; Reduce the volume

        # self.GBPalWhiteOutWithDelay3()
        # self.ClearScreen()
        # self.UpdateSprites()
        # self.LoadHpBarAndStatusTilePatterns()
        self.DE = BattleHudTiles1  #  source
        self.HL = vChars2 tile $6d  #  dest
        # 	lb bc, BANK(BattleHudTiles1), 3

        # self.CopyVideoDataDouble()  #  ·│ :L and halfarrow line end
        self.DE = BattleHudTiles2
        self.HL = vChars2 tile $78
        # 	lb bc, BANK(BattleHudTiles2), 1

        # self.CopyVideoDataDouble()  #  │
        self.DE = BattleHudTiles3
        self.HL = vChars2 tile $76
        # 	lb bc, BANK(BattleHudTiles3), 2

        # self.CopyVideoDataDouble()  #  ─ ┘
        self.DE = PTile
        self.HL = vChars2 tile $72
        # 	lb bc, BANK(PTile), 1

        # self.CopyVideoDataDouble()  #  bold P (for PP)
        # 	ldh a, [hTileAnimations]

        # Stack operation: push af
        self.A = 0
        # 	ldh [hTileAnimations], a

        # 	hlcoord 19, 1

        # 	lb bc, 6, 10

        # self.DrawLineBox()  #  Draws the box around name, HP and status
        self.DE = -6
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], "<DOT>"

        self.HL = (self.HL - 1) & 0xFF
        # 	ld [hl], "№"

        # 	hlcoord 19, 9

        # 	lb bc, 8, 6

        # self.DrawLineBox()  #  Draws the box around types, ID No. and OT
        # 	hlcoord 10, 9

        self.DE = Type1Text
        # self.PlaceString()  #  "TYPE1/"
        # 	hlcoord 11, 3

        # 	predef DrawHP

        self.HL = wStatusScreenHPBarColor
        # self.GetHealthBarColor()
        self.B = SET_PAL_STATUS_SCREEN
        # self.RunPaletteCommand()
        # 	hlcoord 16, 6

        self.DE = wLoadedMonStatus
        # self.PrintStatusCondition()
        # Jump to nz, .StatusWritten
        # 	hlcoord 16, 6

        self.DE = OKText
        # self.PlaceString()  #  "OK"
        # .StatusWritten

        # 	hlcoord 9, 6

        self.DE = StatusText
        # self.PlaceString()  #  "STATUS/"
        # 	hlcoord 14, 2

        # self.PrintLevel()  #  Pokémon level
        self.A = [wMonHIndex]
        # 	ld [wPokedexNum], a

        # 	ld [wCurSpecies], a

        # 	predef IndexToPokedex

        # 	hlcoord 3, 7

        self.DE = wPokedexNum
        # 	lb bc, LEADING_ZEROES | 1, 3

        # self.PrintNumber()  #  Pokémon no.
        # 	hlcoord 11, 10

        # 	predef PrintMonType

        self.HL = NamePointers2
        # self..GetStringPointer()
        self.D = self.H
        self.E = self.L
        # 	hlcoord 9, 1

        # self.PlaceString()  #  Pokémon name
        self.HL = OTPointers
        # self..GetStringPointer()
        self.D = self.H
        self.E = self.L
        # 	hlcoord 12, 16

        # self.PlaceString()  #  OT
        # 	hlcoord 12, 14

        self.DE = wLoadedMonOTID
        # 	lb bc, LEADING_ZEROES | 2, 5

        # self.PrintNumber()  #  ID Number
        self.D = 0x0
        # self.PrintStatsBox()
        # self.Delay3()
        # self.GBPalNormal()
        # 	hlcoord 1, 0

        # self.LoadFlippedFrontSpriteByMonIndex()  #  draw Pokémon picture
        self.A = [wCurPartySpecies]
        # self.PlayCry()
        # self.WaitForTextScrollButtonPress()
        # Stack operation: pop af
        # 	ldh [hTileAnimations], a

        return
        # 

        # .GetStringPointer

        self.A = [wMonDataLocation]
        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.A = [wMonDataLocation]
        # Compare A with DAYCARE_DATA
        # 	ret z

        self.A = [wWhichPokemon]
        # Jump to SkipFixedLengthTextEntries
        # 

        # LABEL: OTPointers
        # 	dw wPartyMonOT

        # 	dw wEnemyMonOT

        # 	dw wBoxMonOT

        # 	dw wDayCareMonOT

        # 

        # LABEL: NamePointers2
        # 	dw wPartyMonNicks

        # 	dw wEnemyMonNicks

        # 	dw wBoxMonNicks

        # 	dw wDayCareMonName

        # 

        # LABEL: Type1Text
        # 	db   "TYPE1/"

        # 	next ""

        # 	; fallthrough

        # LABEL: Type2Text
        # 	db   "TYPE2/"

        # 	next ""

        # 	; fallthrough

        # LABEL: IDNoText
        # 	db   "<ID>№/"

        # 	next ""

        # 	; fallthrough

        # LABEL: OTText
        # 	db   "OT/"

        # 	next "@"

        # 

        # LABEL: StatusText
        # 	db "STATUS/@"

        # 

        # LABEL: OKText
        # 	db "OK@"

        # 

        # ; Draws a line starting from hl high b and wide c

        # LABEL: DrawLineBox
        self.DE = 0xSCREEN_WIDT  #  New line
        # .PrintVerticalLine

        # 	ld [hl], $78 ; │

        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .PrintVerticalLine
        # 	ld [hl], $77 ; ┘

        self.HL = (self.HL - 1) & 0xFF
        # .PrintHorizLine

        # 	ld [hl], $76 ; ─

        self.HL = (self.HL - 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .PrintHorizLine
        # 	ld [hl], $6f ; ← (halfarrow ending)

        return
        # 

        # PTile: INCBIN "gfx/font/P.1bpp"

        # 

        # LABEL: PrintStatsBox
        self.A = self.D
        self.A = self.A & self.A  #  a is 0 from the status screen
        # Jump to nz, .DifferentBox
        # 	hlcoord 0, 8

        self.B = 8
        self.C = 8
        # self.TextBoxBorder()  #  Draws the box
        # 	hlcoord 1, 9 ; Start printing stats from here

        self.BC = 0x19  #  Number offset
        # Jump to .PrintStats
        # .DifferentBox

        # 	hlcoord 9, 2

        self.B = 8
        self.C = 9
        # self.TextBoxBorder()
        # 	hlcoord 11, 3

        self.BC = 0x18
        # .PrintStats

        # Stack operation: push bc
        # Stack operation: push hl
        self.DE = StatsText
        # self.PlaceString()
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.HL = (self.HL + BC) & 0xFF
        self.DE = wLoadedMonAttack
        # 	lb bc, 2, 3

        # self.PrintStat()
        self.DE = wLoadedMonDefense
        # self.PrintStat()
        self.DE = wLoadedMonSpeed
        # self.PrintStat()
        self.DE = wLoadedMonSpecial
        # Jump to PrintNumber
        # LABEL: PrintStat
        # Stack operation: push hl
        # self.PrintNumber()
        # Stack operation: pop hl
        self.DE = SCREEN_WIDTH * 2
        self.HL = (self.HL + DE) & 0xFF
        return
        # 

        # LABEL: StatsText
        # 	db   "ATTACK"

        # 	next "DEFENSE"

        # 	next "SPEED"

        # 	next "SPECIAL@"

        # 

        # LABEL: StatusScreen2
        # 	ldh a, [hTileAnimations]

        # Stack operation: push af
        self.A = 0
        # 	ldh [hTileAnimations], a

        # 	ldh [hAutoBGTransferEnabled], a

        self.BC = NUM_MOVES + 1
        self.HL = wMoves
        # self.FillMemory()
        self.HL = wLoadedMonMoves
        self.DE = wMoves
        self.BC = NUM_MOVES
        # self.CopyData()
        # 	callfar FormatMovesString

        # 	hlcoord 9, 2

        # 	lb bc, 5, 10

        # self.ClearScreenArea()  #  Clear under name
        # 	hlcoord 19, 3

        # 	ld [hl], $78

        # 	hlcoord 0, 8

        self.B = 8
        self.C = 18
        # self.TextBoxBorder()  #  Draw move container
        # 	hlcoord 2, 9

        self.DE = wMovesString
        # self.PlaceString()  #  Print moves
        self.A = [wNumMovesMinusOne]
        self.A = (self.A + 1) & 0xFF
        self.C = self.A
        self.A = 0x4
        self.A = (self.A - self.C) & 0xFF
        self.B = self.A  #  Number of moves ?
        # 	hlcoord 11, 10

        self.DE = SCREEN_WIDTH * 2
        self.A = "<BOLD_P>"
        # self.StatusScreen_PrintPP()  #  Print "PP"
        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, .InitPP
        self.C = self.A
        self.A = "-"
        # self.StatusScreen_PrintPP()  #  Fill the rest with --
        # .InitPP

        self.HL = wLoadedMonMoves
        # 	decoord 14, 10

        self.B = 0
        # .PrintPP

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .PPDone
        # Stack operation: push bc
        # Stack operation: push hl
        # Stack operation: push de
        self.HL = wCurrentMenuItem
        self.A = [hl]
        # Stack operation: push af
        self.A = self.B
        # 	ld [hl], a

        # Stack operation: push hl
        # 	callfar GetMaxPP

        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hl], a

        # Stack operation: pop de
        # Stack operation: pop hl
        # Stack operation: push hl
        self.BC = wPartyMon1PP - wPartyMon1Moves - 1
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        self.A = self.A & PP_MASK
        # 	ld [wStatusScreenCurrentPP], a

        self.H = self.D
        self.L = self.E
        # Stack operation: push hl
        self.DE = wStatusScreenCurrentPP
        # 	lb bc, 1, 2

        # self.PrintNumber()
        self.A = "/"
        # 	ld [hli], a

        self.DE = wMaxPP
        # 	lb bc, 1, 2

        # self.PrintNumber()
        # Stack operation: pop hl
        self.DE = SCREEN_WIDTH * 2
        self.HL = (self.HL + DE) & 0xFF
        self.D = self.H
        self.E = self.L
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.B = (self.B + 1) & 0xFF
        self.A = self.B
        # Compare A with $4
        # Jump to nz, .PrintPP
        # .PPDone

        # 	hlcoord 9, 3

        self.DE = StatusScreenExpText
        # self.PlaceString()
        self.A = [wLoadedMonLevel]
        # Stack operation: push af
        # Compare A with MAX_LEVEL
        # Jump to z, .Level100
        self.A = (self.A + 1) & 0xFF
        # 	ld [wLoadedMonLevel], a ; Increase temporarily if not 100

        # .Level100

        # 	hlcoord 14, 6

        # 	ld [hl], "<to>"

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # self.PrintLevel()
        # Stack operation: pop af
        # 	ld [wLoadedMonLevel], a

        self.DE = wLoadedMonExp
        # 	hlcoord 12, 4

        # 	lb bc, 3, 7

        # self.PrintNumber()  #  exp
        # self.CalcExpToLevelUp()
        self.DE = wLoadedMonExp
        # 	hlcoord 7, 6

        # 	lb bc, 3, 7

        # self.PrintNumber()  #  exp needed to level up
        # 	hlcoord 9, 0

        # self.StatusScreen_ClearName()
        # 	hlcoord 9, 1

        # self.StatusScreen_ClearName()
        self.A = [wMonHIndex]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        # 	hlcoord 9, 1

        # self.PlaceString()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        # self.WaitForTextScrollButtonPress()
        # Stack operation: pop af
        # 	ldh [hTileAnimations], a

        self.HL = wStatusFlags2
        # 	res BIT_NO_AUDIO_FADE_OUT, [hl]

        self.A = 0x77
        # 	ldh [rAUDVOL], a

        # self.GBPalWhiteOut()
        # Jump to ClearScreen
        # 

        # LABEL: CalcExpToLevelUp
        self.A = [wLoadedMonLevel]
        # Compare A with MAX_LEVEL
        # Jump to z, .atMaxLevel
        self.A = (self.A + 1) & 0xFF
        self.D = self.A
        # 	callfar CalcExperience

        self.HL = wLoadedMonExp + 2
        # 	ldh a, [hExperience + 2]

        self.A = (self.A - [HL]) & 0xFF
        # 	ld [hld], a

        # 	ldh a, [hExperience + 1]

        # 	sbc [hl]

        # 	ld [hld], a

        # 	ldh a, [hExperience]

        # 	sbc [hl]

        # 	ld [hld], a

        return
        # .atMaxLevel

        self.HL = wLoadedMonExp
        self.A = 0
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        return
        # 

        # LABEL: StatusScreenExpText
        # 	db   "EXP POINTS"

        # 	next "LEVEL UP@"

        # 

        # LABEL: StatusScreen_ClearName
        self.BC = 10
        self.A = " "
        # Jump to FillMemory
        # 

        # LABEL: StatusScreen_PrintPP
        # ; print PP or -- c times, going down two rows each time

        # 	ld [hli], a

        # 	ld [hld], a

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, StatusScreen_PrintPP
        return

