class Z80_engine_menus_text_box:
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
        # ; function to draw various text boxes

        # LABEL: DisplayTextBoxID_:
        self.A = [wTextBoxID]
        # Compare A with TWO_OPTION_MENU
        # Jump to z, DisplayTwoOptionMenu
        self.C = self.A
        self.HL = TextBoxFunctionTable
        self.DE = 3
        # self.SearchTextBoxTable()
        # Jump to c, .functionTableMatch
        self.HL = TextBoxCoordTable
        self.DE = 5
        # self.SearchTextBoxTable()
        # Jump to c, .coordTableMatch
        self.HL = TextBoxTextAndCoordTable
        self.DE = 9
        # self.SearchTextBoxTable()
        # Jump to c, .textAndCoordTableMatch
        # .done

        return
        # .functionTableMatch

        self.A = [hli]
        self.H = [hl]
        self.L = self.A  #  hl = address of function
        self.DE = .done
        # Stack operation: push de
        # Jump to hl  #  jump to the function
        # .coordTableMatch

        # self.GetTextBoxIDCoords()
        # self.GetAddressOfScreenCoords()
        # self.TextBoxBorder()
        return
        # .textAndCoordTableMatch

        # self.GetTextBoxIDCoords()
        # Stack operation: push hl
        # self.GetAddressOfScreenCoords()
        # self.TextBoxBorder()
        # Stack operation: pop hl
        # self.GetTextBoxIDText()
        self.A = [wStatusFlags5]
        # Stack operation: push af
        self.A = [wStatusFlags5]
        # 	set BIT_NO_TEXT_DELAY, a

        # 	ld [wStatusFlags5], a

        # self.PlaceString()
        # Stack operation: pop af
        # 	ld [wStatusFlags5], a

        # self.UpdateSprites()
        return
        # 

        # ; function to search a table terminated with $ff for a byte matching c in increments of de

        # ; sets carry flag if a match is found and clears carry flag if not

        # LABEL: SearchTextBoxTable
        self.DE = (self.DE - 1) & 0xFF
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .notFound
        # Compare A with c
        # Jump to z, .found
        self.HL = (self.HL + DE) & 0xFF
        # Jump to .loop
        # .found

        # 	scf

        # .notFound

        return
        # 

        # ; function to load coordinates from the TextBoxCoordTable or the TextBoxTextAndCoordTable

        # ; INPUT:

        # ; hl = address of coordinates

        # ; OUTPUT:

        # ; b = height

        # ; c = width

        # ; d = row of upper left corner

        # ; e = column of upper left corner

        # LABEL: GetTextBoxIDCoords
        self.A = [hli]  #  column of upper left corner
        self.E = self.A
        self.A = [hli]  #  row of upper left corner
        self.D = self.A
        self.A = [hli]  #  column of lower right corner
        self.A = (self.A - self.E) & 0xFF
        self.A = (self.A - 1) & 0xFF
        self.C = self.A  #  c = width
        self.A = [hli]  #  row of lower right corner
        self.A = (self.A - self.D) & 0xFF
        self.A = (self.A - 1) & 0xFF
        self.B = self.A  #  b = height
        return
        # 

        # ; function to load a text address and text coordinates from the TextBoxTextAndCoordTable

        # LABEL: GetTextBoxIDText
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A  #  de = address of text
        # Stack operation: push de  #  save text address
        self.A = [hli]
        self.E = self.A  #  column of upper left corner of text
        self.A = [hl]
        self.D = self.A  #  row of upper left corner of text
        # self.GetAddressOfScreenCoords()
        # Stack operation: pop de  #  restore text address
        return
        # 

        # ; function to point hl to the screen coordinates

        # ; INPUT:

        # ; d = row

        # ; e = column

        # ; OUTPUT:

        # ; hl = address of upper left corner of text box

        # LABEL: GetAddressOfScreenCoords
        # Stack operation: push bc
        # 	hlcoord 0, 0

        self.BC = 20
        # .loop ; loop to add d rows to the base address

        self.A = self.D
        self.A = self.A & self.A
        # Jump to z, .addedRows
        self.HL = (self.HL + BC) & 0xFF
        self.D = (self.D - 1) & 0xFF
        # Jump to .loop
        # .addedRows

        # Stack operation: pop bc
        self.HL = (self.HL + DE) & 0xFF
        return
        # 

        # INCLUDE "data/text_boxes.asm"

        # 

        # LABEL: DisplayMoneyBox
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.A = MONEY_BOX_TEMPLATE
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # 	hlcoord 13, 1

        self.B = 1
        self.C = 6
        # self.ClearScreenArea()
        # 	hlcoord 12, 1

        self.DE = wPlayerMoney
        self.C = 3 | LEADING_ZEROES | MONEY_SIGN
        # self.PrintBCDNumber()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        return
        # 

        # LABEL: CurrencyString
        # 	db "      ¥@"

        # 

        # LABEL: DoBuySellQuitMenu
        self.A = [wStatusFlags5]
        # 	set BIT_NO_TEXT_DELAY, a

        # 	ld [wStatusFlags5], a

        self.A = 0
        # 	ld [wChosenMenuItem], a

        self.A = BUY_SELL_QUIT_MENU_TEMPLATE
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 0x2
        # 	ld [wMaxMenuItem], a

        self.A = 0x1
        # 	ld [wTopMenuItemY], a

        self.A = 0x1
        # 	ld [wTopMenuItemX], a

        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        # 	ld [wMenuWatchMovingOutOfBounds], a

        self.A = [wStatusFlags5]
        # 	res BIT_NO_TEXT_DELAY, a

        # 	ld [wStatusFlags5], a

        # self.HandleMenuInput()
        # self.PlaceUnfilledArrowMenuCursor()
        # 	bit B_PAD_A, a

        # Jump to nz, .pressedA
        # 	bit B_PAD_B, a ; always true since only A/B are watched

        # Jump to z, .pressedA
        self.A = CANCELLED_MENU
        # 	ld [wMenuExitMethod], a

        # Jump to .quit
        # .pressedA

        self.A = CHOSE_MENU_ITEM
        # 	ld [wMenuExitMethod], a

        self.A = [wCurrentMenuItem]
        # 	ld [wChosenMenuItem], a

        self.B = self.A
        self.A = [wMaxMenuItem]
        # Compare A with b
        # Jump to z, .quit
        return
        # .quit

        self.A = CANCELLED_MENU
        # 	ld [wMenuExitMethod], a

        self.A = [wCurrentMenuItem]
        # 	ld [wChosenMenuItem], a

        # 	scf

        return
        # 

        # ; displays a menu with two options to choose from

        # ; b = Y of upper left corner of text region

        # ; c = X of upper left corner of text region

        # ; hl = address where the text box border should be drawn

        # LABEL: DisplayTwoOptionMenu
        # Stack operation: push hl
        self.A = [wStatusFlags5]
        # 	set BIT_NO_TEXT_DELAY, a

        # 	ld [wStatusFlags5], a

        # 

        # ; pointless because both values are overwritten before they are read

        self.A = 0
        # 	ld [wChosenMenuItem], a

        # 	ld [wMenuExitMethod], a

        # 

        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 0x1
        # 	ld [wMaxMenuItem], a

        self.A = self.B
        # 	ld [wTopMenuItemY], a

        self.A = self.C
        # 	ld [wTopMenuItemX], a

        self.A = 0
        # 	ld [wLastMenuItem], a

        # 	ld [wMenuWatchMovingOutOfBounds], a

        # Stack operation: push hl
        self.HL = wTwoOptionMenuID
        # 	bit BIT_SECOND_MENU_OPTION_DEFAULT, [hl]

        # 	res BIT_SECOND_MENU_OPTION_DEFAULT, [hl]

        # Jump to z, .storeCurrentMenuItem
        self.A = (self.A + 1) & 0xFF
        # .storeCurrentMenuItem

        # 	ld [wCurrentMenuItem], a

        # Stack operation: pop hl
        # Stack operation: push hl
        # Stack operation: push hl
        # self.TwoOptionMenu_SaveScreenTiles()
        self.A = [wTwoOptionMenuID]
        self.HL = TwoOptionMenuStrings
        self.E = self.A
        self.D = 0x0
        self.A = 0x5
        # .menuStringLoop

        self.HL = (self.HL + DE) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .menuStringLoop
        self.A = [hli]
        self.C = self.A
        self.A = [hli]
        self.B = self.A
        self.E = self.L
        self.D = self.H
        # Stack operation: pop hl
        # Stack operation: push de
        self.A = [wTwoOptionMenuID]
        # Compare A with TRADE_CANCEL_MENU
        # Jump to nz, .notTradeCancelMenu
        # self.CableClub_TextBoxBorder()
        # Jump to .afterTextBoxBorder
        # .notTradeCancelMenu

        # self.TextBoxBorder()
        # .afterTextBoxBorder

        # self.UpdateSprites()
        # Stack operation: pop hl
        self.A = [hli]
        self.A = self.A & self.A  #  put blank line before first menu item?
        self.BC = 20 + 2
        # Jump to z, .noBlankLine
        self.BC = 2 * 20 + 2
        # .noBlankLine

        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        # Stack operation: pop hl
        self.HL = (self.HL + BC) & 0xFF
        # self.PlaceString()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.A = [wTwoOptionMenuID]
        # Compare A with NO_YES_MENU
        # Jump to nz, .notNoYesMenu
        # ; No/Yes menu

        # ; this menu type ignores the B button

        # ; it only seems to be used when confirming the deletion of a save file

        self.A = 0
        # 	ld [wTwoOptionMenuID], a

        self.A = [wMiscFlags]
        # Stack operation: push af
        # Stack operation: push hl
        self.HL = wMiscFlags
        # 	bit BIT_NO_MENU_BUTTON_SOUND, [hl]

        # 	set BIT_NO_MENU_BUTTON_SOUND, [hl]

        # Stack operation: pop hl
        # .noYesMenuInputLoop

        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, .noYesMenuInputLoop  #  try again if B was not pressed
        # Stack operation: pop af
        # Stack operation: pop hl
        # 	ld [wMiscFlags], a

        self.A = SFX_PRESS_AB
        # self.PlaySound()
        # Jump to .pressedAButton
        # .notNoYesMenu

        self.A = 0
        # 	ld [wTwoOptionMenuID], a

        # self.HandleMenuInput()
        # Stack operation: pop hl
        # 	bit B_PAD_B, a

        # Jump to nz, .choseSecondMenuItem  #  automatically choose the second option if B is pressed
        # .pressedAButton

        self.A = [wCurrentMenuItem]
        # 	ld [wChosenMenuItem], a

        self.A = self.A & self.A
        # Jump to nz, .choseSecondMenuItem
        # ; chose first menu item

        self.A = CHOSE_FIRST_ITEM
        # 	ld [wMenuExitMethod], a

        self.C = 15
        # self.DelayFrames()
        # self.TwoOptionMenu_RestoreScreenTiles()
        self.A = self.A & self.A
        return
        # .choseSecondMenuItem

        self.A = 1
        # 	ld [wCurrentMenuItem], a

        # 	ld [wChosenMenuItem], a

        self.A = CHOSE_SECOND_ITEM
        # 	ld [wMenuExitMethod], a

        self.C = 15
        # self.DelayFrames()
        # self.TwoOptionMenu_RestoreScreenTiles()
        # 	scf

        return
        # 

        # ; Some of the wider/taller two option menus will not have the screen areas

        # ; they cover be fully saved/restored by the two functions below.

        # ; The bottom and right edges of the menu may remain after the function returns.

        # 

        # LABEL: TwoOptionMenu_SaveScreenTiles
        self.DE = wBuffer
        # 	lb bc, 5, 6

        # .loop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Stack operation: push bc
        self.BC = SCREEN_WIDTH - 6
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = 0x6
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: TwoOptionMenu_RestoreScreenTiles
        self.DE = wBuffer
        # 	lb bc, 5, 6

        # .loop

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Stack operation: push bc
        self.BC = SCREEN_WIDTH - 6
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = 6
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # self.UpdateSprites()
        return
        # 

        # INCLUDE "data/yes_no_menu_strings.asm"

        # 

        # LABEL: DisplayFieldMoveMonMenu
        self.A = 0
        self.HL = wFieldMoves
        # 	ld [hli], a ; wFieldMoves

        # 	ld [hli], a ; wFieldMoves + 1

        # 	ld [hli], a ; wFieldMoves + 2

        # 	ld [hli], a ; wFieldMoves + 3

        # 	ld [hli], a ; wNumFieldMoves

        # 	ld [hl], 12 ; wFieldMovesLeftmostXCoord

        # self.GetMonFieldMoves()
        self.A = [wNumFieldMoves]
        self.A = self.A & self.A
        # Jump to nz, .fieldMovesExist
        # 

        # ; no field moves

        # 	hlcoord 11, 11

        self.B = 5
        self.C = 7
        # self.TextBoxBorder()
        # self.UpdateSprites()
        self.A = 12
        # 	ldh [hFieldMoveMonMenuTopMenuItemX], a

        # 	hlcoord 13, 12

        self.DE = PokemonMenuEntries
        # Jump to PlaceString
        # 

        # .fieldMovesExist

        # Stack operation: push af
        # 

        # ; Calculate the text box position and dimensions based on the leftmost X coord

        # ; of the field move names before adjusting for the number of field moves.

        # 	hlcoord 0, 11

        self.A = [wFieldMovesLeftmostXCoord]
        self.A = (self.A - 1) & 0xFF
        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.B = 5
        self.A = 18
        self.A = (self.A - self.E) & 0xFF
        self.C = self.A
        # Stack operation: pop af
        # 

        # ; For each field move, move the top of the text box up 2 rows while the leaving

        # ; the bottom of the text box at the bottom of the screen.

        self.DE = -SCREEN_WIDTH * 2
        # .textBoxHeightLoop

        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B + 1) & 0xFF
        self.B = (self.B + 1) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .textBoxHeightLoop
        # 

        # ; Make space for an extra blank row above the top field move.

        self.DE = 0x-SCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B + 1) & 0xFF
        # 

        # self.TextBoxBorder()
        # self.UpdateSprites()
        # 

        # ; Calculate the position of the first field move name to print.

        # 	hlcoord 0, 12

        self.A = [wFieldMovesLeftmostXCoord]
        self.A = (self.A + 1) & 0xFF
        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.DE = -SCREEN_WIDTH * 2
        self.A = [wNumFieldMoves]
        # .calcFirstFieldMoveYLoop

        self.HL = (self.HL + DE) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .calcFirstFieldMoveYLoop
        # 

        self.A = 0
        # 	ld [wNumFieldMoves], a

        self.DE = wFieldMoves
        # .printNamesLoop

        # Stack operation: push hl
        self.HL = FieldMoveNames
        self.A = [de]
        self.A = self.A & self.A
        # Jump to z, .donePrintingNames
        self.DE = (self.DE + 1) & 0xFF
        self.B = self.A  #  index of name
        # .skipNamesLoop ; skip past names before the name we want

        self.B = (self.B - 1) & 0xFF
        # Jump to z, .reachedName
        # .skipNameLoop ; skip past current name

        self.A = [hli]
        # Compare A with "@"
        # Jump to nz, .skipNameLoop
        # Jump to .skipNamesLoop
        # .reachedName

        self.B = self.H
        self.C = self.L
        # Stack operation: pop hl
        # Stack operation: push de
        self.D = self.B
        self.E = self.C
        # self.PlaceString()
        self.BC = SCREEN_WIDTH * 2
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop de
        # Jump to .printNamesLoop
        # 

        # .donePrintingNames

        # Stack operation: pop hl
        self.A = [wFieldMovesLeftmostXCoord]
        # 	ldh [hFieldMoveMonMenuTopMenuItemX], a

        # 	hlcoord 0, 12

        self.A = [wFieldMovesLeftmostXCoord]
        self.A = (self.A + 1) & 0xFF
        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.DE = PokemonMenuEntries
        # Jump to PlaceString
        # 

        # INCLUDE "data/moves/field_move_names.asm"

        # 

        # LABEL: PokemonMenuEntries
        # 	db   "STATS"

        # 	next "SWITCH"

        # 	next "CANCEL@"

        # 

        # LABEL: GetMonFieldMoves
        self.A = [wWhichPokemon]
        self.HL = wPartyMon1Moves
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.D = self.H
        self.E = self.L
        self.C = NUM_MOVES + 1
        self.HL = wFieldMoves
        # .loop

        # Stack operation: push hl
        # .nextMove

        self.C = (self.C - 1) & 0xFF
        # Jump to z, .done
        self.A = [de]  #  move ID
        self.A = self.A & self.A
        # Jump to z, .done
        self.B = self.A
        self.DE = (self.DE + 1) & 0xFF
        self.HL = FieldMoveDisplayData
        # .fieldMoveLoop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .nextMove  #  if the move is not a field move
        # Compare A with b
        # Jump to z, .foundFieldMove
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .fieldMoveLoop
        # .foundFieldMove

        self.A = self.B
        # 	ld [wLastFieldMoveID], a

        self.A = [hli]  #  field move name index
        self.B = [hl]  #  field move leftmost X coordinate
        # Stack operation: pop hl
        # 	ld [hli], a ; store name index in wFieldMoves

        self.A = [wNumFieldMoves]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wNumFieldMoves], a

        self.A = [wFieldMovesLeftmostXCoord]
        # Compare A with b
        # Jump to c, .skipUpdatingLeftmostXCoord
        self.A = self.B
        # 	ld [wFieldMovesLeftmostXCoord], a

        # .skipUpdatingLeftmostXCoord

        self.A = [wLastFieldMoveID]
        self.B = self.A
        # Jump to .loop
        # .done

        # Stack operation: pop hl
        return
        # 

        # INCLUDE "data/moves/field_moves.asm"


