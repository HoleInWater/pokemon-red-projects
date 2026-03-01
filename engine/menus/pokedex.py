class Z80_engine_menus_pokedex:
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
        # LABEL: ShowPokedexMenu
        # self.GBPalWhiteOut()
        # self.ClearScreen()
        # self.UpdateSprites()
        self.A = [wListScrollOffset]
        # Stack operation: push af
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wListScrollOffset], a

        # 	ld [wLastMenuItem], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wPokedexNum], a

        # 	ldh [hJoy7], a

        # .setUpGraphics

        self.B = SET_PAL_GENERIC
        # self.RunPaletteCommand()
        # 	callfar LoadPokedexTilePatterns

        # .doPokemonListMenu

        self.HL = wTopMenuItemY
        self.A = 3
        # 	ld [hli], a ; top menu item Y

        self.A = 0
        # 	ld [hli], a ; top menu item X

        self.A = (self.A + 1) & 0xFF
        # 	ld [wMenuWatchMovingOutOfBounds], a

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = 6
        # 	ld [hli], a ; max menu item ID

        # 	ld [hl], PAD_LEFT | PAD_RIGHT | PAD_B | PAD_A

        # self.HandlePokedexListMenu()
        # Jump to c, .goToSideMenu  #  if the player chose a pokemon from the list
        # .exitPokedex

        self.A = 0
        # 	ld [wMenuWatchMovingOutOfBounds], a

        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        # 	ldh [hJoy7], a

        # 	ld [wUnusedOverrideSimulatedJoypadStatesIndex], a

        # 	ld [wOverrideSimulatedJoypadStatesMask], a

        # Stack operation: pop af
        # 	ld [wListScrollOffset], a

        # self.GBPalWhiteOutWithDelay3()
        # self.RunDefaultPaletteCommand()
        # Jump to ReloadMapData
        # .goToSideMenu

        # self.HandlePokedexSideMenu()
        self.B = (self.B - 1) & 0xFF
        # Jump to z, .exitPokedex  #  if the player chose Quit
        self.B = (self.B - 1) & 0xFF
        # Jump to z, .doPokemonListMenu  #  if pokemon not seen or player pressed B button
        # Jump to .setUpGraphics  #  if pokemon data or area was shown
        # 

        # ; handles the menu on the lower right in the pokedex screen

        # ; OUTPUT:

        # ; b = reason for exiting menu

        # ; 00: showed pokemon data or area

        # ; 01: the player chose Quit

        # ; 02: the pokemon has not been seen yet or the player pressed the B button

        # LABEL: HandlePokedexSideMenu
        # self.PlaceUnfilledArrowMenuCursor()
        self.A = [wCurrentMenuItem]
        # Stack operation: push af
        self.B = self.A
        self.A = [wLastMenuItem]
        # Stack operation: push af
        self.A = [wListScrollOffset]
        # Stack operation: push af
        # 	add b

        self.A = (self.A + 1) & 0xFF
        # 	ld [wPokedexNum], a

        self.A = [wPokedexNum]
        # Stack operation: push af
        self.A = [wDexMaxSeenMon]
        # Stack operation: push af  #  this doesn't need to be preserved
        self.HL = wPokedexSeen
        # self.IsPokemonBitSet()
        self.B = 2
        # Jump to z, .exitSideMenu
        # self.PokedexToIndex()
        self.HL = wTopMenuItemY
        self.A = 10
        # 	ld [hli], a ; top menu item Y

        self.A = 15
        # 	ld [hli], a ; top menu item X

        self.A = 0
        # 	ld [hli], a ; current menu item ID

        self.HL = (self.HL + 1) & 0xFF
        self.A = 3
        # 	ld [hli], a ; max menu item ID

        # 	;ld a, PAD_A | PAD_B

        # 	ld [hli], a ; menu watched keys (A button and B button)

        self.A = 0
        # 	ld [hli], a ; old menu item ID

        # 	ld [wMenuWatchMovingOutOfBounds], a

        # .handleMenuInput

        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        self.B = 2
        # Jump to nz, .buttonBPressed
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, .choseData
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .choseCry
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .choseArea
        # .choseQuit

        self.B = 1
        # .exitSideMenu

        # Stack operation: pop af
        # 	ld [wDexMaxSeenMon], a

        # Stack operation: pop af
        # 	ld [wPokedexNum], a

        # Stack operation: pop af
        # 	ld [wListScrollOffset], a

        # Stack operation: pop af
        # 	ld [wLastMenuItem], a

        # Stack operation: pop af
        # 	ld [wCurrentMenuItem], a

        # Stack operation: push bc
        # 	hlcoord 0, 3

        self.DE = 20
        # 	lb bc, " ", 13

        # self.DrawTileLine()  #  cover up the menu cursor in the pokemon list
        # Stack operation: pop bc
        return
        # 

        # .buttonBPressed

        # Stack operation: push bc
        # 	hlcoord 15, 10

        self.DE = 20
        # 	lb bc, " ", 7

        # self.DrawTileLine()  #  cover up the menu cursor in the side menu
        # Stack operation: pop bc
        # Jump to .exitSideMenu
        # 

        # .choseData

        # self.ShowPokedexDataInternal()
        self.B = 0
        # Jump to .exitSideMenu
        # 

        # ; play pokemon cry

        # .choseCry

        self.A = [wPokedexNum]
        # self.GetCryData()
        # self.PlaySound()
        # Jump to .handleMenuInput
        # 

        # .choseArea

        # 	predef LoadTownMap_Nest ; display pokemon areas

        self.B = 0
        # Jump to .exitSideMenu
        # 

        # ; handles the list of pokemon on the left of the pokedex screen

        # ; sets carry flag if player presses A, unsets carry flag if player presses B

        # LABEL: HandlePokedexListMenu
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # ; draw the horizontal line separating the seen and owned amounts from the menu

        # 	hlcoord 15, 8

        self.A = "─"
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	hlcoord 14, 0

        # 	ld [hl], $71 ; vertical line tile

        # 	hlcoord 14, 1

        # self.DrawPokedexVerticalLine()
        # 	hlcoord 14, 9

        # self.DrawPokedexVerticalLine()
        self.HL = wPokedexSeen
        self.B = wPokedexSeenEnd - wPokedexSeen
        # self.CountSetBits()
        self.DE = wNumSetBits
        # 	hlcoord 16, 3

        # 	lb bc, 1, 3

        # self.PrintNumber()  #  print number of seen pokemon
        self.HL = wPokedexOwned
        self.B = wPokedexOwnedEnd - wPokedexOwned
        # self.CountSetBits()
        self.DE = wNumSetBits
        # 	hlcoord 16, 6

        # 	lb bc, 1, 3

        # self.PrintNumber()  #  print number of owned pokemon
        # 	hlcoord 16, 2

        self.DE = PokedexSeenText
        # self.PlaceString()
        # 	hlcoord 16, 5

        self.DE = PokedexOwnText
        # self.PlaceString()
        # 	hlcoord 1, 1

        self.DE = PokedexContentsText
        # self.PlaceString()
        # 	hlcoord 16, 10

        self.DE = PokedexMenuItemsText
        # self.PlaceString()
        # ; find the highest pokedex number among the pokemon the player has seen

        self.HL = wPokedexSeenEnd - 1
        self.B = (wPokedexSeenEnd - wPokedexSeen) * 8 + 1
        # .maxSeenPokemonLoop

        self.A = [hld]
        self.C = 8
        # .maxSeenPokemonInnerLoop

        self.B = (self.B - 1) & 0xFF
        # 	sla a

        # Jump to c, .storeMaxSeenPokemon
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .maxSeenPokemonInnerLoop
        # Jump to .maxSeenPokemonLoop
        # 

        # .storeMaxSeenPokemon

        self.A = self.B
        # 	ld [wDexMaxSeenMon], a

        # .loop

        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	hlcoord 4, 2

        # 	lb bc, 14, 10

        # self.ClearScreenArea()
        # 	hlcoord 1, 3

        self.A = [wListScrollOffset]
        # 	ld [wPokedexNum], a

        self.D = 7
        self.A = [wDexMaxSeenMon]
        # Compare A with 7
        # Jump to nc, .printPokemonLoop
        self.D = self.A
        self.A = (self.A - 1) & 0xFF
        # 	ld [wMaxMenuItem], a

        # ; loop to print pokemon pokedex numbers and names

        # ; if the player has owned the pokemon, it puts a pokeball beside the name

        # .printPokemonLoop

        self.A = [wPokedexNum]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wPokedexNum], a

        # Stack operation: push af
        # Stack operation: push de
        # Stack operation: push hl
        self.DE = 0x-SCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF
        self.DE = wPokedexNum
        # 	lb bc, LEADING_ZEROES | 1, 3

        # self.PrintNumber()
        self.DE = 0xSCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        # Stack operation: push hl
        self.HL = wPokedexOwned
        # self.IsPokemonBitSet()
        # Stack operation: pop hl
        self.A = " "
        # Jump to z, .writeTile
        self.A = 0x72  #  pokeball tile
        # .writeTile

        # 	ld [hl], a ; put a pokeball next to pokemon that the player has owned

        # Stack operation: push hl
        self.HL = wPokedexSeen
        # self.IsPokemonBitSet()
        # Jump to nz, .getPokemonName  #  if the player has seen the pokemon
        self.DE = .dashedLine  #  print a dashed line in place of the name if the player hasn't seen the pokemon
        # Jump to .skipGettingName
        # .dashedLine ; for unseen pokemon in the list

        # 	db "----------@"

        # .getPokemonName

        # self.PokedexToIndex()
        # self.GetMonName()
        # .skipGettingName

        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        # self.PlaceString()
        # Stack operation: pop hl
        self.BC = 0x2 * SCREEN_WIDT
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop de
        # Stack operation: pop af
        # 	ld [wPokedexNum], a

        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .printPokemonLoop
        self.A = 01
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        # self.GBPalNormal()
        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, .buttonBPressed
        # .checkIfUpPressed

        # 	bit B_PAD_UP, a

        # Jump to z, .checkIfDownPressed
        # .upPressed ; scroll up one row

        self.A = [wListScrollOffset]
        self.A = self.A & self.A
        # Jump to z, .loop
        self.A = (self.A - 1) & 0xFF
        # 	ld [wListScrollOffset], a

        # Jump to .loop
        # .checkIfDownPressed

        # 	bit B_PAD_DOWN, a

        # Jump to z, .checkIfRightPressed
        # .downPressed ; scroll down one row

        self.A = [wDexMaxSeenMon]
        # Compare A with 7
        # Jump to c, .loop  #  can't if the list is shorter than 7
        self.A = (self.A - 7) & 0xFF
        self.B = self.A
        self.A = [wListScrollOffset]
        # Compare A with b
        # Jump to z, .loop
        self.A = (self.A + 1) & 0xFF
        # 	ld [wListScrollOffset], a

        # Jump to .loop
        # .checkIfRightPressed

        # 	bit B_PAD_RIGHT, a

        # Jump to z, .checkIfLeftPressed
        # .rightPressed ; scroll down 7 rows

        self.A = [wDexMaxSeenMon]
        # Compare A with 7
        # Jump to c, .loop  #  can't if the list is shorter than 7
        self.A = (self.A - 6) & 0xFF
        self.B = self.A
        self.A = [wListScrollOffset]
        # 	add 7

        # 	ld [wListScrollOffset], a

        # Compare A with b
        # Jump to c, .loop
        self.B = (self.B - 1) & 0xFF
        self.A = self.B
        # 	ld [wListScrollOffset], a

        # Jump to .loop
        # .checkIfLeftPressed ; scroll up 7 rows

        # 	bit B_PAD_LEFT, a

        # Jump to z, .buttonAPressed
        # .leftPressed

        self.A = [wListScrollOffset]
        self.A = (self.A - 7) & 0xFF
        # 	ld [wListScrollOffset], a

        # Jump to nc, .loop
        self.A = 0
        # 	ld [wListScrollOffset], a

        # Jump to .loop
        # .buttonAPressed

        # 	scf

        return
        # .buttonBPressed

        self.A = self.A & self.A
        return
        # 

        # LABEL: DrawPokedexVerticalLine
        self.C = 9  #  height of line
        self.DE = 0xSCREEN_WIDT
        self.A = 0x71  #  vertical line tile
        # .loop

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        # 	xor 1 ; toggle between vertical line tile and box tile

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: PokedexSeenText
        # 	db "SEEN@"

        # 

        # LABEL: PokedexOwnText
        # 	db "OWN@"

        # 

        # LABEL: PokedexContentsText
        # 	db "CONTENTS@"

        # 

        # LABEL: PokedexMenuItemsText
        # 	db   "DATA"

        # 	next "CRY"

        # 	next "AREA"

        # 	next "QUIT@"

        # 

        # ; tests if a pokemon's bit is set in the seen or owned pokemon bit fields

        # ; INPUT:

        # ; [wPokedexNum] = pokedex number

        # ; hl = address of bit field

        # LABEL: IsPokemonBitSet
        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = FLAG_TEST
        # 	predef FlagActionPredef

        self.A = self.C
        self.A = self.A & self.A
        return
        # 

        # ; function to display pokedex data from outside the pokedex

        # LABEL: ShowPokedexData
        # self.GBPalWhiteOutWithDelay3()
        # self.ClearScreen()
        # self.UpdateSprites()
        # 	callfar LoadPokedexTilePatterns ; load pokedex tiles

        # 

        # ; function to display pokedex data from inside the pokedex

        # LABEL: ShowPokedexDataInternal
        self.HL = wStatusFlags2
        # 	set BIT_NO_AUDIO_FADE_OUT, [hl]

        self.A = 0x33  #  3/7 volume
        # 	ldh [rAUDVOL], a

        # self.GBPalWhiteOut()  #  zero all palettes
        # self.ClearScreen()
        self.A = [wPokedexNum]
        # 	ld [wCurPartySpecies], a

        # Stack operation: push af
        self.B = SET_PAL_POKEDEX
        # self.RunPaletteCommand()
        # Stack operation: pop af
        # 	ld [wPokedexNum], a

        # 	ldh a, [hTileAnimations]

        # Stack operation: push af
        self.A = 0
        # 	ldh [hTileAnimations], a

        # 

        # 	hlcoord 0, 0

        self.DE = 1
        # 	lb bc, $64, SCREEN_WIDTH

        # self.DrawTileLine()  #  draw top border
        # 

        # 	hlcoord 0, 17

        self.B = 0x6f
        # self.DrawTileLine()  #  draw bottom border
        # 

        # 	hlcoord 0, 1

        self.DE = 20
        # 	lb bc, $66, $10

        # self.DrawTileLine()  #  draw left border
        # 

        # 	hlcoord 19, 1

        self.B = 0x67
        # self.DrawTileLine()  #  draw right border
        # 

        self.A = 0x63  #  upper left corner tile
        # 	ldcoord_a 0, 0

        self.A = 0x65  #  upper right corner tile
        # 	ldcoord_a 19, 0

        self.A = 0x6c  #  lower left corner tile
        # 	ldcoord_a 0, 17

        self.A = 0x6e  #  lower right corner tile
        # 	ldcoord_a 19, 17

        # 

        # 	hlcoord 0, 9

        self.DE = PokedexDataDividerLine
        # self.PlaceString()  #  draw horizontal divider line
        # 

        # 	hlcoord 9, 6

        self.DE = HeightWeightText
        # self.PlaceString()
        # 

        # self.GetMonName()
        # 	hlcoord 9, 2

        # self.PlaceString()
        # 

        self.HL = PokedexEntryPointers
        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.E = self.A
        self.D = [hl]  #  de = address of pokedex entry
        # 

        # 	hlcoord 9, 4

        # self.PlaceString()  #  print species name
        # 

        self.H = self.B
        self.L = self.C
        # Stack operation: push de
        self.A = [wPokedexNum]
        # Stack operation: push af
        # self.IndexToPokedex()
        # 

        # 	hlcoord 2, 8

        self.A = "№"
        # 	ld [hli], a

        self.A = "<DOT>"
        # 	ld [hli], a

        self.DE = wPokedexNum
        # 	lb bc, LEADING_ZEROES | 1, 3

        # self.PrintNumber()  #  print pokedex number
        # 

        self.HL = wPokedexOwned
        # self.IsPokemonBitSet()
        # Stack operation: pop af
        # 	ld [wPokedexNum], a

        self.A = [wCurPartySpecies]
        # 	ld [wCurSpecies], a

        # Stack operation: pop de
        # 

        # Stack operation: push af
        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        # 

        # self.Delay3()
        # self.GBPalNormal()
        # self.GetMonHeader()  #  load pokemon picture location
        # 	hlcoord 1, 1

        # self.LoadFlippedFrontSpriteByMonIndex()  #  draw pokemon picture
        self.A = [wCurPartySpecies]
        # self.PlayCry()
        # 

        # Stack operation: pop hl
        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: pop af
        # 

        self.A = self.C
        self.A = self.A & self.A
        # Jump to z, .waitForButtonPress  #  if the pokemon has not been owned, don't print the height, weight, or description
        self.DE = (self.DE + 1) & 0xFF  #  de = address of feet (height)
        self.A = [de]  #  reads feet, but a is overwritten without being used
        # 	hlcoord 12, 6

        # 	lb bc, 1, 2

        # self.PrintNumber()  #  print feet (height)
        self.A = "′"
        # 	ld [hl], a

        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF  #  de = address of inches (height)
        # 	hlcoord 15, 6

        # 	lb bc, LEADING_ZEROES | 1, 2

        # self.PrintNumber()  #  print inches (height)
        self.A = "″"
        # 	ld [hl], a

        # ; now print the weight (note that weight is stored in tenths of pounds internally)

        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF  #  de = address of upper byte of weight
        # Stack operation: push de
        # ; put weight in big-endian order at hDexWeight

        self.HL = hDexWeight
        self.A = [hl]  #  save existing value of [hDexWeight]
        # Stack operation: push af
        self.A = [de]  #  a = upper byte of weight
        # 	ld [hli], a ; store upper byte of weight in [hDexWeight]

        self.A = [hl]  #  save existing value of [hDexWeight + 1]
        # Stack operation: push af
        self.DE = (self.DE - 1) & 0xFF
        self.A = [de]  #  a = lower byte of weight
        # 	ld [hl], a ; store lower byte of weight in [hDexWeight + 1]

        self.DE = hDexWeight
        # 	hlcoord 11, 8

        # 	lb bc, 2, 5 ; 2 bytes, 5 digits

        # self.PrintNumber()  #  print weight
        # 	hlcoord 14, 8

        # 	ldh a, [hDexWeight + 1]

        self.A = (self.A - 10) & 0xFF
        # 	ldh a, [hDexWeight]

        # 	sbc 0

        # Jump to nc, .next
        # 	ld [hl], "0" ; if the weight is less than 10, put a 0 before the decimal point

        # .next

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hli]
        # 	ld [hld], a ; make space for the decimal point by moving the last digit forward one tile

        # 	ld [hl], "<DOT>" ; decimal point tile

        # Stack operation: pop af
        # 	ldh [hDexWeight + 1], a ; restore original value of [hDexWeight + 1]

        # Stack operation: pop af
        # 	ldh [hDexWeight], a ; restore original value of [hDexWeight]

        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF  #  hl = address of pokedex description text
        # 	bccoord 1, 11

        self.A = %10
        # 	ldh [hClearLetterPrintingDelayFlags], a

        # self.TextCommandProcessor()  #  print pokedex description text
        self.A = 0
        # 	ldh [hClearLetterPrintingDelayFlags], a

        # .waitForButtonPress

        # self.JoypadLowSensitivity()
        # 	ldh a, [hJoy5]

        self.A = self.A & PAD_A | PAD_B
        # Jump to z, .waitForButtonPress
        # Stack operation: pop af
        # 	ldh [hTileAnimations], a

        # self.GBPalWhiteOut()
        # self.ClearScreen()
        # self.RunDefaultPaletteCommand()
        # self.LoadTextBoxTilePatterns()
        # self.GBPalNormal()
        self.HL = wStatusFlags2
        # 	res BIT_NO_AUDIO_FADE_OUT, [hl]

        self.A = 0x77  #  max volume
        # 	ldh [rAUDVOL], a

        return
        # 

        # LABEL: HeightWeightText
        # 	db   "HT  ?′??″"

        # 	next "WT   ???lb@"

        # 

        # ; XXX does anything point to this?

        # LABEL: PokeText
        # 	db "#@"

        # 

        # ; horizontal line that divides the pokedex text description from the rest of the data

        # LABEL: PokedexDataDividerLine
        # 	db $68, $69, $6B, $69, $6B, $69, $6B, $69, $6B, $6B

        # 	db $6B, $6B, $69, $6B, $69, $6B, $69, $6B, $69, $6A

        # 	db "@"

        # 

        # ; draws a line of tiles

        # ; INPUT:

        # ; b = tile ID

        # ; c = number of tile ID's to write

        # ; de = amount to destination address after each tile (1 for horizontal, 20 for vertical)

        # ; hl = destination address

        # LABEL: DrawTileLine
        # Stack operation: push bc
        # Stack operation: push de
        # .loop

        # 	ld [hl], b

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Stack operation: pop de
        # Stack operation: pop bc
        return
        # 

        # INCLUDE "data/pokemon/dex_entries.asm"

        # 

        # LABEL: PokedexToIndex
        # 	; converts the Pokédex number at [wPokedexNum] to an index

        # Stack operation: push bc
        # Stack operation: push hl
        self.A = [wPokedexNum]
        self.B = self.A
        self.C = 0
        self.HL = PokedexOrder
        # 

        # .loop ; go through the list until we find an entry with a matching dex number

        self.C = (self.C + 1) & 0xFF
        self.A = [hli]
        # Compare A with b
        # Jump to nz, .loop
        # 

        self.A = self.C
        # 	ld [wPokedexNum], a

        # Stack operation: pop hl
        # Stack operation: pop bc
        return
        # 

        # LABEL: IndexToPokedex
        # 	; converts the index number at [wPokedexNum] to a Pokédex number

        # Stack operation: push bc
        # Stack operation: push hl
        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.HL = PokedexOrder
        self.B = 0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wPokedexNum], a

        # Stack operation: pop hl
        # Stack operation: pop bc
        return
        # 

        # INCLUDE "data/pokemon/dex_order.asm"


