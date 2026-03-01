class Z80_engine_menus_naming_screen:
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
        # LABEL: AskName
        # self.SaveScreenTilesToBuffer1()
        # self.GetPredefRegisters()
        # Stack operation: push hl
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # 	hlcoord 0, 0

        self.B = 4
        self.C = 11
        # self.z, ClearScreenArea()  #  only if in wild battle
        self.A = [wCurPartySpecies]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.HL = DoYouWantToNicknameText
        # self.PrintText()
        # 	hlcoord 14, 7

        # 	lb bc, 8, 15

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # Stack operation: pop hl
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .declinedNickname
        self.A = [wUpdateSpritesEnabled]
        # Stack operation: push af
        self.A = 0
        # 	ld [wUpdateSpritesEnabled], a

        # Stack operation: push hl
        self.A = NAME_MON_SCREEN
        # 	ld [wNamingScreenType], a

        # self.DisplayNamingScreen()
        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, .inBattle
        # self.ReloadMapSpriteTilePatterns()
        # .inBattle

        # self.LoadScreenTilesFromBuffer1()
        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [wUpdateSpritesEnabled], a

        self.A = [wStringBuffer]
        # Compare A with "@"
        # 	ret nz

        # .declinedNickname

        self.D = self.H
        self.E = self.L
        self.HL = wNameBuffer
        self.BC = 0xNAME_LENGT
        # Jump to CopyData
        # 

        # LABEL: DoYouWantToNicknameText
        # 	text_far _DoYouWantToNicknameText

        # 	text_end

        # 

        # LABEL: DisplayNameRaterScreen:
        self.HL = wBuffer
        self.A = 0
        # 	ld [wUpdateSpritesEnabled], a

        self.A = NAME_MON_SCREEN
        # 	ld [wNamingScreenType], a

        # self.DisplayNamingScreen()
        # self.GBPalWhiteOutWithDelay3()
        # self.RestoreScreenTilesAndReloadTilePatterns()
        # self.LoadGBPal()
        self.A = [wStringBuffer]
        # Compare A with "@"
        # Jump to z, .playerCancelled
        self.HL = wPartyMonNicks
        self.BC = 0xNAME_LENGT
        self.A = [wWhichPokemon]
        # self.AddNTimes()
        self.E = self.L
        self.D = self.H
        self.HL = wBuffer
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.A = self.A & self.A
        return
        # .playerCancelled

        # 	scf

        return
        # 

        # LABEL: DisplayNamingScreen
        # Stack operation: push hl
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # self.GBPalWhiteOutWithDelay3()
        # self.ClearScreen()
        # self.UpdateSprites()
        self.B = SET_PAL_GENERIC
        # self.RunPaletteCommand()
        # self.LoadHpBarAndStatusTilePatterns()
        # self.LoadEDTile()
        # 	farcall LoadMonPartySpriteGfx

        # 	hlcoord 0, 4

        self.B = 9
        self.C = 18
        # self.TextBoxBorder()
        # self.PrintNamingText()
        self.A = 3
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        # 	ld [wLastMenuItem], a

        # 	ld [wCurrentMenuItem], a

        self.A = 0xff
        # 	ld [wMenuWatchedKeys], a

        self.A = 7
        # 	ld [wMaxMenuItem], a

        self.A = "@"
        # 	ld [wStringBuffer], a

        self.A = 0
        self.HL = wNamingScreenSubmitName
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [wAnimCounter], a

        # .selectReturnPoint

        # self.PrintAlphabet()
        # self.GBPalNormal()
        # .ABStartReturnPoint

        self.A = [wNamingScreenSubmitName]
        self.A = self.A & self.A
        # Jump to nz, .submitNickname
        # self.PrintNicknameAndUnderscores()
        # .dPadReturnPoint

        # self.PlaceMenuCursor()
        # .inputLoop

        self.A = [wCurrentMenuItem]
        # Stack operation: push af
        # 	farcall AnimatePartyMon_ForceSpeed1

        # Stack operation: pop af
        # 	ld [wCurrentMenuItem], a

        # self.JoypadLowSensitivity()
        # 	ldh a, [hJoyPressed]

        self.A = self.A & self.A
        # Jump to z, .inputLoop
        self.HL = .namingScreenButtonFunctions
        # .checkForPressedButton

        # 	sla a

        # Jump to c, .foundPressedButton
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .checkForPressedButton
        # .foundPressedButton

        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Stack operation: push de
        # Jump to hl
        # 

        # .submitNickname

        # Stack operation: pop de
        self.HL = wStringBuffer
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # self.GBPalWhiteOutWithDelay3()
        # self.ClearScreen()
        # self.ClearSprites()
        # self.RunDefaultPaletteCommand()
        # self.GBPalNormal()
        self.A = 0
        # 	ld [wAnimCounter], a

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to z, LoadTextBoxTilePatterns
        # 	jpfar LoadHudTilePatterns

        # 

        # .namingScreenButtonFunctions

        # 	dw .dPadReturnPoint

        # 	dw .pressedDown

        # 	dw .dPadReturnPoint

        # 	dw .pressedUp

        # 	dw .dPadReturnPoint

        # 	dw .pressedLeft

        # 	dw .dPadReturnPoint

        # 	dw .pressedRight

        # 	dw .ABStartReturnPoint

        # 	dw .pressedStart

        # 	dw .selectReturnPoint

        # 	dw .pressedSelect

        # 	dw .ABStartReturnPoint

        # 	dw .pressedB

        # 	dw .ABStartReturnPoint

        # 	dw .pressedA

        # 

        # .pressedA_changedCase

        # Stack operation: pop de
        self.DE = .selectReturnPoint
        # Stack operation: push de
        # .pressedSelect

        self.A = [wAlphabetCase]
        # 	xor $1

        # 	ld [wAlphabetCase], a

        return
        # 

        # .pressedStart

        self.A = 1
        # 	ld [wNamingScreenSubmitName], a

        return
        # 

        # .pressedA

        self.A = [wCurrentMenuItem]
        # Compare A with $5  #  "ED" row
        # Jump to nz, .didNotPressED
        self.A = [wTopMenuItemX]
        # Compare A with $11  #  "ED" column
        # Jump to z, .pressedStart
        # .didNotPressED

        self.A = [wCurrentMenuItem]
        # Compare A with $6  #  case switch row
        # Jump to nz, .didNotPressCaseSwitch
        self.A = [wTopMenuItemX]
        # Compare A with $1  #  case switch column
        # Jump to z, .pressedA_changedCase
        # .didNotPressCaseSwitch

        self.HL = wMenuCursorLocation
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # 	ld [wNamingScreenLetter], a

        # self.CalcStringLength()
        self.A = [wNamingScreenLetter]
        # Compare A with "ﾞ"
        self.DE = Dakutens
        # Jump to z, .dakutensAndHandakutens
        # Compare A with "ﾟ"
        self.DE = Handakutens
        # Jump to z, .dakutensAndHandakutens
        self.A = [wNamingScreenType]
        # Compare A with NAME_MON_SCREEN
        # Jump to nc, .checkMonNameLength
        self.A = [wNamingScreenNameLength]
        # Compare A with $7  #  max length of player/rival names
        # Jump to .checkNameLength
        # .checkMonNameLength

        self.A = [wNamingScreenNameLength]
        # Compare A with $a  #  max length of pokemon nicknames
        # .checkNameLength

        # Jump to c, .addLetter
        return
        # 

        # .dakutensAndHandakutens

        # Stack operation: push hl
        # self.DakutensAndHandakutens()
        # Stack operation: pop hl
        # 	ret nc

        self.HL = (self.HL - 1) & 0xFF
        # .addLetter

        self.A = [wNamingScreenLetter]
        # 	ld [hli], a

        # 	ld [hl], "@"

        self.A = SFX_PRESS_AB
        # self.PlaySound()
        return
        # .pressedB

        self.A = [wNamingScreenNameLength]
        self.A = self.A & self.A
        # 	ret z

        # self.CalcStringLength()
        self.HL = (self.HL - 1) & 0xFF
        # 	ld [hl], "@"

        return
        # .pressedRight

        self.A = [wCurrentMenuItem]
        # Compare A with $6
        # 	ret z ; can't scroll right on bottom row

        self.A = [wTopMenuItemX]
        # Compare A with $11  #  max
        # Jump to z, .wrapToFirstColumn
        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # Jump to .done
        # .wrapToFirstColumn

        self.A = 0x1
        # Jump to .done
        # .pressedLeft

        self.A = [wCurrentMenuItem]
        # Compare A with $6
        # 	ret z ; can't scroll right on bottom row

        self.A = [wTopMenuItemX]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .wrapToLastColumn
        self.A = (self.A - 1) & 0xFF
        # Jump to .done
        # .wrapToLastColumn

        self.A = 0x11  #  max
        # Jump to .done
        # .pressedUp

        self.A = [wCurrentMenuItem]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wCurrentMenuItem], a

        self.A = self.A & self.A
        # 	ret nz

        self.A = 0x6  #  wrap to bottom row
        # 	ld [wCurrentMenuItem], a

        self.A = 0x1  #  force left column
        # Jump to .done
        # .pressedDown

        self.A = [wCurrentMenuItem]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wCurrentMenuItem], a

        # Compare A with $7
        # Jump to nz, .wrapToTopRow
        self.A = 0x1
        # 	ld [wCurrentMenuItem], a

        # Jump to .done
        # .wrapToTopRow

        # Compare A with $6
        # 	ret nz

        self.A = 0x1
        # .done

        # 	ld [wTopMenuItemX], a

        # Jump to EraseMenuCursor
        # 

        # LABEL: LoadEDTile
        self.DE = ED_Tile
        self.HL = vFont tile $70
        # 	; BUG: BANK("Home") should be BANK(ED_Tile), although it coincidentally works as-is

        # 	lb bc, BANK("Home"), (ED_TileEnd - ED_Tile) / $8

        # Jump to CopyVideoDataDouble
        # 

        # LABEL: ED_Tile
        # 	INCBIN "gfx/font/ED.1bpp"

        # LABEL: ED_TileEnd
        # 

        # LABEL: PrintAlphabet
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = [wAlphabetCase]
        self.A = self.A & self.A
        self.DE = LowerCaseAlphabet
        # Jump to nz, .lowercase
        self.DE = UpperCaseAlphabet
        # .lowercase

        # 	hlcoord 2, 5

        # 	lb bc, 5, 9 ; 5 rows, 9 columns

        # .outerLoop

        # Stack operation: push bc
        # .innerLoop

        self.A = [de]
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        self.BC = SCREEN_WIDTH + 2
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .outerLoop
        # self.PlaceString()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # Jump to Delay3
        # 

        # INCLUDE "data/text/alphabets.asm"

        # 

        # LABEL: PrintNicknameAndUnderscores
        # self.CalcStringLength()
        self.A = self.C
        # 	ld [wNamingScreenNameLength], a

        # 	hlcoord 10, 2

        # 	lb bc, 1, 10

        # self.ClearScreenArea()
        # 	hlcoord 10, 2

        self.DE = wStringBuffer
        # self.PlaceString()
        # 	hlcoord 10, 3

        self.A = [wNamingScreenType]
        # Compare A with NAME_MON_SCREEN
        # Jump to nc, .pokemon1
        self.B = 7  #  player or rival max name length
        # Jump to .playerOrRival1
        # .pokemon1

        self.B = 10  #  pokemon max name length
        # .playerOrRival1

        self.A = 0x76  #  underscore tile id
        # .placeUnderscoreLoop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .placeUnderscoreLoop
        self.A = [wNamingScreenType]
        # Compare A with NAME_MON_SCREEN
        self.A = [wNamingScreenNameLength]
        # Jump to nc, .pokemon2
        # Compare A with 7  #  player or rival max name length
        # Jump to .playerOrRival2
        # .pokemon2

        # Compare A with 10  #  pokemon max name length
        # .playerOrRival2

        # Jump to nz, .emptySpacesRemaining
        # 	; when all spaces are filled, force the cursor onto the ED tile

        # self.EraseMenuCursor()
        self.A = 0x11  #  "ED" x coord
        # 	ld [wTopMenuItemX], a

        self.A = 0x5  #  "ED" y coord
        # 	ld [wCurrentMenuItem], a

        self.A = [wNamingScreenType]
        # Compare A with NAME_MON_SCREEN
        self.A = 9  #  keep the last underscore raised
        # Jump to nc, .pokemon3
        self.A = 6  #  keep the last underscore raised
        # .pokemon3

        # .emptySpacesRemaining

        self.C = self.A
        self.B = 0x0
        # 	hlcoord 10, 3

        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], $77 ; raised underscore tile id

        return
        # 

        # LABEL: DakutensAndHandakutens
        # Stack operation: push de
        # self.CalcStringLength()
        self.HL = (self.HL - 1) & 0xFF
        self.A = [hl]
        # Stack operation: pop hl
        self.DE = 0x2
        # self.IsInArray()
        # 	ret nc

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # 	ld [wNamingScreenLetter], a

        return
        # 

        # INCLUDE "data/text/dakutens.asm"

        # 

        # ; calculates the length of the string at wStringBuffer and stores it in c

        # LABEL: CalcStringLength
        self.HL = wStringBuffer
        self.C = 0x0
        # .loop

        self.A = [hl]
        # Compare A with "@"
        # 	ret z

        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C + 1) & 0xFF
        # Jump to .loop
        # 

        # LABEL: PrintNamingText
        # 	hlcoord 0, 1

        self.A = [wNamingScreenType]
        self.DE = YourTextString
        self.A = self.A & self.A
        # Jump to z, .notNickname
        self.DE = RivalsTextString
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .notNickname
        self.A = [wCurPartySpecies]
        # 	ld [wMonPartySpriteSpecies], a

        # Stack operation: push af
        # 	farcall WriteMonPartySpriteOAMBySpecies

        # Stack operation: pop af
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        # 	hlcoord 4, 1

        # self.PlaceString()
        self.HL = 0x1
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], "の" ; leftover from Japanese version; blank tile $c9 in English

        # 	hlcoord 1, 3

        self.DE = NicknameTextString
        # Jump to .placeString
        # .notNickname

        # self.PlaceString()
        self.L = self.C
        self.H = self.B
        self.DE = NameTextString
        # .placeString

        # Jump to PlaceString
        # 

        # LABEL: YourTextString
        # 	db "YOUR @"

        # 

        # LABEL: RivalsTextString
        # 	db "RIVAL's @"

        # 

        # LABEL: NameTextString
        # 	db "NAME?@"

        # 

        # LABEL: NicknameTextString
        # 	db "NICKNAME?@"


