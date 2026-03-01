class Z80_home_window:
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
        # LABEL: HandleMenuInput:
        self.A = 0
        # 	ld [wPartyMenuAnimMonEnabled], a

        # 

        # LABEL: HandleMenuInput_:
        # 	ldh a, [hDownArrowBlinkCount1]

        # Stack operation: push af
        # 	ldh a, [hDownArrowBlinkCount2]

        # Stack operation: push af  #  save existing values on stack
        self.A = 0
        # 	ldh [hDownArrowBlinkCount1], a ; blinking down arrow timing value 1

        self.A = 6
        # 	ldh [hDownArrowBlinkCount2], a ; blinking down arrow timing value 2

        # .loop1

        self.A = 0
        # 	ld [wAnimCounter], a ; counter for pokemon shaking animation

        # self.PlaceMenuCursor()
        # self.Delay3()
        # .loop2

        # Stack operation: push hl
        self.A = [wPartyMenuAnimMonEnabled]
        self.A = self.A & self.A  #  is it a pokemon selection menu?
        # Jump to z, .getJoypadState
        # 	farcall AnimatePartyMon ; shake mini sprite of selected pokemon

        # .getJoypadState

        # Stack operation: pop hl
        # self.JoypadLowSensitivity()
        # 	ldh a, [hJoy5]

        self.A = self.A & self.A  #  was a key pressed?
        # Jump to nz, .keyPressed
        # Stack operation: push hl
        # 	hlcoord 18, 11 ; coordinates of blinking down arrow in some menus

        # self.HandleDownArrowBlinkTiming()  #  blink down arrow (if any)
        # Stack operation: pop hl
        self.A = [wMenuJoypadPollCount]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .giveUpWaiting
        # Jump to .loop2
        # .giveUpWaiting

        # ; if a key wasn't pressed within the specified number of checks

        # Stack operation: pop af
        # 	ldh [hDownArrowBlinkCount2], a

        # Stack operation: pop af
        # 	ldh [hDownArrowBlinkCount1], a ; restore previous values

        self.A = 0
        # 	ld [wMenuWrappingEnabled], a ; disable menu wrapping

        return
        # .keyPressed

        self.A = 0
        # 	ld [wCheckFor180DegreeTurn], a

        # 	ldh a, [hJoy5]

        self.B = self.A
        # 	bit B_PAD_UP, a

        # Jump to z, .checkIfDownPressed
        # .upPressed

        self.A = [wCurrentMenuItem]  #  selected menu item
        self.A = self.A & self.A  #  already at the top of the menu?
        # Jump to z, .alreadyAtTop
        # .notAtTop

        self.A = (self.A - 1) & 0xFF
        # 	ld [wCurrentMenuItem], a ; move selected menu item up one space

        # Jump to .checkOtherKeys
        # .alreadyAtTop

        self.A = [wMenuWrappingEnabled]
        self.A = self.A & self.A  #  is wrapping around enabled?
        # Jump to z, .noWrappingAround
        self.A = [wMaxMenuItem]
        # 	ld [wCurrentMenuItem], a ; wrap to the bottom of the menu

        # Jump to .checkOtherKeys
        # .checkIfDownPressed

        # 	bit B_PAD_DOWN, a

        # Jump to z, .checkOtherKeys
        # .downPressed

        self.A = [wCurrentMenuItem]
        self.A = (self.A + 1) & 0xFF
        self.C = self.A
        self.A = [wMaxMenuItem]
        # Compare A with c
        # Jump to nc, .notAtBottom
        # .alreadyAtBottom

        self.A = [wMenuWrappingEnabled]
        self.A = self.A & self.A  #  is wrapping around enabled?
        # Jump to z, .noWrappingAround
        self.C = 0x00  #  wrap from bottom to top
        # .notAtBottom

        self.A = self.C
        # 	ld [wCurrentMenuItem], a

        # .checkOtherKeys

        self.A = [wMenuWatchedKeys]
        self.A = self.A & self.B  #  does the menu care about any of the pressed keys?
        # Jump to z, .loop1
        # .checkIfAButtonOrBButtonPressed

        # 	ldh a, [hJoy5]

        self.A = self.A & PAD_A | PAD_B
        # Jump to z, .skipPlayingSound
        # .AButtonOrBButtonPressed

        # Stack operation: push hl
        self.HL = wMiscFlags
        # 	bit BIT_NO_MENU_BUTTON_SOUND, [hl]

        # Stack operation: pop hl
        # Jump to nz, .skipPlayingSound
        self.A = SFX_PRESS_AB
        # self.PlaySound()
        # .skipPlayingSound

        # Stack operation: pop af
        # 	ldh [hDownArrowBlinkCount2], a

        # Stack operation: pop af
        # 	ldh [hDownArrowBlinkCount1], a ; restore previous values

        self.A = 0
        # 	ld [wMenuWrappingEnabled], a ; disable menu wrapping

        # 	ldh a, [hJoy5]

        return
        # .noWrappingAround

        self.A = [wMenuWatchMovingOutOfBounds]
        self.A = self.A & self.A  #  should we return if the user tried to go past the top or bottom?
        # Jump to z, .checkOtherKeys
        # Jump to .checkIfAButtonOrBButtonPressed
        # 

        # LABEL: PlaceMenuCursor:
        self.A = [wTopMenuItemY]
        self.A = self.A & self.A  #  is the y coordinate 0?
        # Jump to z, .adjustForXCoord
        # 	hlcoord 0, 0

        self.BC = 0xSCREEN_WIDT
        # .topMenuItemLoop

        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .topMenuItemLoop
        # .adjustForXCoord

        self.A = [wTopMenuItemX]
        self.B = 0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: push hl
        self.A = [wLastMenuItem]
        self.A = self.A & self.A  #  was the previous menu id 0?
        # Jump to z, .checkForArrow1
        # Stack operation: push af
        # 	ldh a, [hUILayoutFlags]

        # 	bit BIT_DOUBLE_SPACED_MENU, a

        # Jump to z, .doubleSpaced1
        self.BC = 0xSCREEN_WIDT
        # Jump to .getOldMenuItemScreenPosition
        # .doubleSpaced1

        self.BC = SCREEN_WIDTH * 2
        # .getOldMenuItemScreenPosition

        # Stack operation: pop af
        # .oldMenuItemLoop

        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .oldMenuItemLoop
        # .checkForArrow1

        self.A = [hl]
        # Compare A with "▶"  #  was an arrow next to the previously selected menu item?
        # Jump to nz, .skipClearingArrow
        # .clearArrow

        self.A = [wTileBehindCursor]
        # 	ld [hl], a

        # .skipClearingArrow

        # Stack operation: pop hl
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, .checkForArrow2
        # Stack operation: push af
        # 	ldh a, [hUILayoutFlags]

        # 	bit BIT_DOUBLE_SPACED_MENU, a

        # Jump to z, .doubleSpaced2
        self.BC = 0xSCREEN_WIDT
        # Jump to .getCurrentMenuItemScreenPosition
        # .doubleSpaced2

        self.BC = SCREEN_WIDTH * 2
        # .getCurrentMenuItemScreenPosition

        # Stack operation: pop af
        # .currentMenuItemLoop

        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .currentMenuItemLoop
        # .checkForArrow2

        self.A = [hl]
        # Compare A with "▶"  #  has the right arrow already been placed?
        # Jump to z, .skipSavingTile  #  if so, don't lose the saved tile
        # 	ld [wTileBehindCursor], a ; save tile before overwriting with right arrow

        # .skipSavingTile

        self.A = "▶"  #  place right arrow
        # 	ld [hl], a

        self.A = self.L
        # 	ld [wMenuCursorLocation], a

        self.A = self.H
        # 	ld [wMenuCursorLocation + 1], a

        self.A = [wCurrentMenuItem]
        # 	ld [wLastMenuItem], a

        return
        # 

        # ; This is used to mark a menu cursor other than the one currently being

        # ; manipulated. In the case of submenus, this is used to show the location of

        # ; the menu cursor in the parent menu. In the case of swapping items in list,

        # ; this is used to mark the item that was first chosen to be swapped.

        # LABEL: PlaceUnfilledArrowMenuCursor:
        self.B = self.A
        self.A = [wMenuCursorLocation]
        self.L = self.A
        self.A = [wMenuCursorLocation + 1]
        self.H = self.A
        # 	ld [hl], "▷"

        self.A = self.B
        return
        # 

        # ; Replaces the menu cursor with a blank space.

        # LABEL: EraseMenuCursor:
        self.A = [wMenuCursorLocation]
        self.L = self.A
        self.A = [wMenuCursorLocation + 1]
        self.H = self.A
        # 	ld [hl], " "

        return
        # 

        # ; This toggles a blinking down arrow at hl on and off after a delay has passed.

        # ; This is often called even when no blinking is occurring.

        # ; The reason is that most functions that call this initialize hDownArrowBlinkCount1 to 0.

        # ; The effect is that if the tile at hl is initialized with a down arrow,

        # ; this function will toggle that down arrow on and off, but if the tile isn't

        # ; initialized with a down arrow, this function does nothing.

        # ; That allows this to be called without worrying about if a down arrow should

        # ; be blinking.

        # LABEL: HandleDownArrowBlinkTiming:
        self.A = [hl]
        self.B = self.A
        self.A = "▼"
        # Compare A with b
        # Jump to nz, .downArrowOff
        # .downArrowOn

        # 	ldh a, [hDownArrowBlinkCount1]

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hDownArrowBlinkCount1], a

        # 	ret nz

        # 	ldh a, [hDownArrowBlinkCount2]

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hDownArrowBlinkCount2], a

        # 	ret nz

        self.A = " "
        # 	ld [hl], a

        self.A = 0xff
        # 	ldh [hDownArrowBlinkCount1], a

        self.A = 0x06
        # 	ldh [hDownArrowBlinkCount2], a

        return
        # .downArrowOff

        # 	ldh a, [hDownArrowBlinkCount1]

        self.A = self.A & self.A
        # 	ret z

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hDownArrowBlinkCount1], a

        # 	ret nz

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hDownArrowBlinkCount1], a

        # 	ldh a, [hDownArrowBlinkCount2]

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hDownArrowBlinkCount2], a

        # 	ret nz

        self.A = 0x06
        # 	ldh [hDownArrowBlinkCount2], a

        self.A = "▼"
        # 	ld [hl], a

        return
        # 

        # ; The following code either enables or disables the automatic drawing of

        # ; text boxes by DisplayTextID. Both functions cause DisplayTextID to wait

        # ; for a button press after displaying text (unless [wEnteringCableClub] is set).

        # 

        # LABEL: EnableAutoTextBoxDrawing:
        self.A = 0
        # Jump to AutoTextBoxDrawingCommon
        # 

        # LABEL: DisableAutoTextBoxDrawing:
        self.A = 1 << BIT_NO_AUTO_TEXT_BOX
        # 

        # LABEL: AutoTextBoxDrawingCommon:
        # 	ld [wAutoTextBoxDrawingControl], a

        self.A = 0
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a ; make DisplayTextID wait for button press

        return
        # 

        # LABEL: PrintText:
        # ; Print text hl at (1, 14).

        # Stack operation: push hl
        self.A = MESSAGE_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # self.UpdateSprites()
        # self.Delay3()
        # Stack operation: pop hl
        # LABEL: PrintText_NoCreatingTextBox:
        # 	bccoord 1, 14

        # Jump to TextCommandProcessor

