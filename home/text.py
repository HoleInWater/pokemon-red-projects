class Z80_home_text:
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
        # LABEL: TextBoxBorder:
        # ; Draw a c×b text box at hl.

        # 

        # 	; top row

        # Stack operation: push hl
        self.A = "┌"
        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF  #  "─"
        # self..PlaceChars()
        self.A = (self.A + 1) & 0xFF  #  "┐"
        # 	ld [hl], a

        # Stack operation: pop hl
        # 

        self.DE = 0xSCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF
        # 

        # 	; middle rows

        # .next

        # Stack operation: push hl
        self.A = "│"
        # 	ld [hli], a

        self.A = " "
        # self..PlaceChars()
        # 	ld [hl], "│"

        # Stack operation: pop hl
        # 

        self.DE = 0xSCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .next
        # 

        # 	; bottom row

        self.A = "└"
        # 	ld [hli], a

        self.A = "─"
        # self..PlaceChars()
        # 	ld [hl], "┘"

        return
        # 

        # LABEL: .PlaceChars:
        # ; Place char a c times.

        self.D = self.C
        # .loop

        # 	ld [hli], a

        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: PlaceString:
        # Stack operation: push hl
        # 

        # LABEL: PlaceNextChar:
        self.A = [de]
        # Compare A with "@"
        # Jump to nz, .NotTerminator
        self.B = self.H
        self.C = self.L
        # Stack operation: pop hl
        return
        # 

        # .NotTerminator

        # Compare A with "<NEXT>"
        # Jump to nz, .NotNext
        self.BC = 0x2 * SCREEN_WIDT
        # 	ldh a, [hUILayoutFlags]

        # 	bit BIT_SINGLE_SPACED_LINES, a

        # Jump to z, .ok
        self.BC = 0xSCREEN_WIDT
        # .ok

        # Stack operation: pop hl
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: push hl
        # Jump to NextChar
        # 

        # .NotNext

        # Compare A with "<LINE>"
        # Jump to nz, .NotLine
        # Stack operation: pop hl
        # 	hlcoord 1, 16

        # Stack operation: push hl
        # Jump to NextChar
        # 

        # .NotLine

        # 

        # ; Check against a dictionary

        # 	dict "<NULL>",    NullChar

        # 	dict "<SCROLL>",  _ContTextNoPause

        # 	dict "<_CONT>",   _ContText

        # 	dict "<PARA>",    Paragraph

        # 	dict "<PAGE>",    PageChar

        # 	dict "<PLAYER>",  PrintPlayerName

        # 	dict "<RIVAL>",   PrintRivalName

        # 	dict "#",         PlacePOKe

        # 	dict "<PC>",      PCChar

        # 	dict "<ROCKET>",  RocketChar

        # 	dict "<TM>",      TMChar

        # 	dict "<TRAINER>", TrainerChar

        # 	dict "<CONT>",    ContText

        # 	dict "<……>",      SixDotsChar

        # 	dict "<DONE>",    DoneText

        # 	dict "<PROMPT>",  PromptText

        # 	dict "<PKMN>",    PlacePKMN

        # 	dict "<DEXEND>",  PlaceDexEnd

        # 	dict "<TARGET>",  PlaceMoveTargetsName

        # 	dict "<USER>",    PlaceMoveUsersName

        # 

        # 	ld [hli], a

        # self.PrintLetterDelay()
        # 

        # LABEL: NextChar:
        self.DE = (self.DE + 1) & 0xFF
        # Jump to PlaceNextChar
        # 

        # LABEL: NullChar:
        self.B = self.H
        self.C = self.L
        # Stack operation: pop hl
        # 	; A "<NULL>" character in a printed string

        # 	; displays an error message with the current value

        # 	; of hTextID in decimal format.

        # 	; This is a debugging leftover.

        self.DE = TextIDErrorText
        self.DE = (self.DE - 1) & 0xFF
        return
        # 

        # LABEL: TextIDErrorText:
        # 	text_far _TextIDErrorText

        # 	text_end

        # 

        # MACRO print_name

        # Stack operation: push de
        self.DE = \1
        # Jump to PlaceCommandCharacter
        # ENDM

        # 

        # PrintPlayerName:: print_name wPlayerName

        # PrintRivalName::  print_name wRivalName

        # 

        # TrainerChar:: print_name TrainerCharText

        # TMChar::      print_name TMCharText

        # PCChar::      print_name PCCharText

        # RocketChar::  print_name RocketCharText

        # PlacePOKe::   print_name PlacePOKeText

        # SixDotsChar:: print_name SixDotsCharText

        # PlacePKMN::   print_name PlacePKMNText

        # 

        # LABEL: PlaceMoveTargetsName:
        # 	ldh a, [hWhoseTurn]

        # 	xor 1

        # Jump to PlaceMoveUsersName.place
        # 

        # LABEL: PlaceMoveUsersName:
        # 	ldh a, [hWhoseTurn]

        # 

        # LABEL: .place
        # Stack operation: push de
        self.A = self.A & self.A
        # Jump to nz, .enemy
        # 

        self.DE = wBattleMonNick
        # Jump to PlaceCommandCharacter
        # 

        # .enemy

        self.DE = EnemyText
        # self.PlaceString()
        self.H = self.B
        self.L = self.C
        self.DE = wEnemyMonNick
        # 	; fallthrough

        # 

        # LABEL: PlaceCommandCharacter:
        # self.PlaceString()
        self.H = self.B
        self.L = self.C
        # Stack operation: pop de
        self.DE = (self.DE + 1) & 0xFF
        # Jump to PlaceNextChar
        # 

        # TMCharText::      db "TM@"

        # TrainerCharText:: db "TRAINER@"

        # PCCharText::      db "PC@"

        # RocketCharText::  db "ROCKET@"

        # PlacePOKeText::   db "POKé@"

        # SixDotsCharText:: db "……@"

        # EnemyText::       db "Enemy @"

        # PlacePKMNText::   db "<PK><MN>@"

        # 

        # LABEL: ContText:
        # Stack operation: push de
        self.B = self.H
        self.C = self.L
        self.HL = ContCharText
        # self.TextCommandProcessor()
        self.H = self.B
        self.L = self.C
        # Stack operation: pop de
        self.DE = (self.DE + 1) & 0xFF
        # Jump to PlaceNextChar
        # 

        # LABEL: ContCharText:
        # 	text_far _ContCharText

        # 	text_end

        # 

        # LABEL: PlaceDexEnd:
        # 	ld [hl], "."

        # Stack operation: pop hl
        return
        # 

        # LABEL: PromptText:
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to z, .ok
        self.A = "▼"
        # 	ldcoord_a 18, 16

        # .ok

        # self.ProtectedDelay3()
        # self.ManualTextScroll()
        self.A = " "
        # 	ldcoord_a 18, 16

        # 

        # LABEL: DoneText:
        # Stack operation: pop hl
        self.DE = .stop
        self.DE = (self.DE - 1) & 0xFF
        return
        # 

        # LABEL: .stop
        # 	text_end

        # 

        # LABEL: Paragraph:
        # Stack operation: push de
        self.A = "▼"
        # 	ldcoord_a 18, 16

        # self.ProtectedDelay3()
        # self.ManualTextScroll()
        # 	hlcoord 1, 13

        # 	lb bc, 4, 18

        # self.ClearScreenArea()
        self.C = 20
        # self.DelayFrames()
        # Stack operation: pop de
        # 	hlcoord 1, 14

        # Jump to NextChar
        # 

        # LABEL: PageChar:
        # Stack operation: push de
        self.A = "▼"
        # 	ldcoord_a 18, 16

        # self.ProtectedDelay3()
        # self.ManualTextScroll()
        # 	hlcoord 1, 10

        # 	lb bc, 7, 18

        # self.ClearScreenArea()
        self.C = 20
        # self.DelayFrames()
        # Stack operation: pop de
        # Stack operation: pop hl
        # 	hlcoord 1, 11

        # Stack operation: push hl
        # Jump to NextChar
        # 

        # LABEL: _ContText:
        self.A = "▼"
        # 	ldcoord_a 18, 16

        # self.ProtectedDelay3()
        # Stack operation: push de
        # self.ManualTextScroll()
        # Stack operation: pop de
        self.A = " "
        # 	ldcoord_a 18, 16

        # LABEL: _ContTextNoPause:
        # Stack operation: push de
        # self.ScrollTextUpOneLine()
        # self.ScrollTextUpOneLine()
        # 	hlcoord 1, 16

        # Stack operation: pop de
        # Jump to NextChar
        # 

        # ; move both rows of text in the normal text box up one row

        # ; always called twice in a row

        # ; first time, copy the two rows of text to the "in between" rows that are usually empty

        # ; second time, copy the bottom row of text into the top row of text

        # LABEL: ScrollTextUpOneLine:
        # 	hlcoord 0, 14 ; top row of text

        # 	decoord 0, 13 ; empty line above text

        self.B = SCREEN_WIDTH * 3
        # .copyText

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .copyText
        # 	hlcoord 1, 16

        self.A = " "
        self.B = SCREEN_WIDTH - 2
        # .clearText

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .clearText
        # 

        self.B = 5
        # .WaitFrame

        # self.DelayFrame()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .WaitFrame
        # 

        return
        # 

        # LABEL: ProtectedDelay3:
        # Stack operation: push bc
        # self.Delay3()
        # Stack operation: pop bc
        return
        # 

        # LABEL: TextCommandProcessor:
        self.A = [wLetterPrintingDelayFlags]
        # Stack operation: push af
        # 	set BIT_TEXT_DELAY, a

        self.E = self.A
        # 	ldh a, [hClearLetterPrintingDelayFlags]

        # 	xor e

        # 	ld [wLetterPrintingDelayFlags], a

        self.A = self.C
        # 	ld [wTextDest], a

        self.A = self.B
        # 	ld [wTextDest + 1], a

        # 

        # LABEL: NextTextCommand:
        self.A = [hli]
        # Compare A with TX_END
        # Jump to nz, .TextCommand
        # Stack operation: pop af
        # 	ld [wLetterPrintingDelayFlags], a

        return
        # 

        # LABEL: .TextCommand
        # Stack operation: push hl
        # Compare A with TX_FAR
        # Jump to z, TextCommand_FAR
        # Compare A with TX_SOUND_POKEDEX_RATING
        # Jump to nc, TextCommand_SOUND
        self.HL = TextCommandJumpTable
        # Stack operation: push bc
        # 	add a

        self.B = 0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Jump to hl
        # 

        # LABEL: TextCommand_BOX:
        # ; draw a box (height, width)

        # Stack operation: pop hl
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        self.B = self.A
        self.A = [hli]
        self.C = self.A
        # Stack operation: push hl
        self.H = self.D
        self.L = self.E
        # self.TextBoxBorder()
        # Stack operation: pop hl
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_START:
        # ; write text until "@"

        # Stack operation: pop hl
        self.D = self.H
        self.E = self.L
        self.H = self.B
        self.L = self.C
        # self.PlaceString()
        self.H = self.D
        self.L = self.E
        self.HL = (self.HL + 1) & 0xFF
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_RAM:
        # ; write text from a ram address (little endian)

        # Stack operation: pop hl
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        # Stack operation: push hl
        self.H = self.B
        self.L = self.C
        # self.PlaceString()
        # Stack operation: pop hl
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_BCD:
        # ; write bcd from address, typically ram

        # Stack operation: pop hl
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        # Stack operation: push hl
        self.H = self.B
        self.L = self.C
        self.C = self.A
        # self.PrintBCDNumber()
        self.B = self.H
        self.C = self.L
        # Stack operation: pop hl
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_MOVE:
        # ; move to a new tile

        # Stack operation: pop hl
        self.A = [hli]
        # 	ld [wTextDest], a

        self.C = self.A
        self.A = [hli]
        # 	ld [wTextDest + 1], a

        self.B = self.A
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_LOW:
        # ; write text at (1,16)

        # Stack operation: pop hl
        # 	bccoord 1, 16 ; second line of dialogue text box

        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_PROMPT_BUTTON:
        # ; wait for button press; show arrow

        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to z, TextCommand_WAIT_BUTTON
        self.A = "▼"
        # 	ldcoord_a 18, 16 ; place down arrow in lower right corner of dialogue text box

        # Stack operation: push bc
        # self.ManualTextScroll()  #  blink arrow and wait for A or B to be pressed
        # Stack operation: pop bc
        self.A = " "
        # 	ldcoord_a 18, 16 ; overwrite down arrow with blank space

        # Stack operation: pop hl
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_SCROLL:
        # ; pushes text up two lines and sets the BC cursor to the border tile

        # ; below the first character column of the text box.

        self.A = " "
        # 	ldcoord_a 18, 16 ; place blank space in lower right corner of dialogue text box

        # self.ScrollTextUpOneLine()
        # self.ScrollTextUpOneLine()
        # Stack operation: pop hl
        # 	bccoord 1, 16 ; second line of dialogue text box

        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_START_ASM:
        # ; run assembly code

        # Stack operation: pop hl
        self.DE = NextTextCommand
        # Stack operation: push de
        # Jump to hl
        # 

        # LABEL: TextCommand_NUM:
        # ; print a number

        # Stack operation: pop hl
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        # Stack operation: push hl
        self.H = self.B
        self.L = self.C
        self.B = self.A
        self.A = self.A & $0F
        self.C = self.A
        self.A = self.B
        self.A = self.A & $F0
        # 	swap a

        # 	set BIT_LEFT_ALIGN, a

        self.B = self.A
        # self.PrintNumber()
        self.B = self.H
        self.C = self.L
        # Stack operation: pop hl
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_PAUSE:
        # ; wait for button press or 30 frames

        # Stack operation: push bc
        # self.Joypad()
        # 	ldh a, [hJoyHeld]

        self.A = self.A & PAD_A | PAD_B
        # Jump to nz, .done
        self.C = 30  #  half a second
        # self.DelayFrames()
        # .done

        # Stack operation: pop bc
        # Stack operation: pop hl
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_SOUND:
        # ; play a sound effect from TextCommandSounds

        # Stack operation: pop hl
        # Stack operation: push bc
        self.HL = (self.HL - 1) & 0xFF
        self.A = [hli]
        self.B = self.A  #  b = text command number that got us here
        # Stack operation: push hl
        self.HL = TextCommandSounds
        # .loop

        self.A = [hli]
        # Compare A with b
        # Jump to z, .play
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # 

        # .play

        # Compare A with TX_SOUND_CRY_NIDORINA
        # Jump to z, .pokemonCry
        # Compare A with TX_SOUND_CRY_PIDGEOT
        # Jump to z, .pokemonCry
        # Compare A with TX_SOUND_CRY_DEWGONG
        # Jump to z, .pokemonCry
        self.A = [hl]
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # Stack operation: pop hl
        # Stack operation: pop bc
        # Jump to NextTextCommand
        # 

        # .pokemonCry

        # Stack operation: push de
        self.A = [hl]
        # self.PlayCry()
        # Stack operation: pop de
        # Stack operation: pop hl
        # Stack operation: pop bc
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommandSounds:
        # 	db TX_SOUND_GET_ITEM_1,           SFX_GET_ITEM_1 ; actually plays SFX_LEVEL_UP when the battle music engine is loaded

        # 	db TX_SOUND_CAUGHT_MON,           SFX_CAUGHT_MON

        # 	db TX_SOUND_POKEDEX_RATING,       SFX_POKEDEX_RATING ; unused

        # 	db TX_SOUND_GET_ITEM_1_DUPLICATE, SFX_GET_ITEM_1 ; unused

        # 	db TX_SOUND_GET_ITEM_2,           SFX_GET_ITEM_2

        # 	db TX_SOUND_GET_KEY_ITEM,         SFX_GET_KEY_ITEM

        # 	db TX_SOUND_DEX_PAGE_ADDED,       SFX_DEX_PAGE_ADDED

        # 	db TX_SOUND_CRY_NIDORINA,         NIDORINA ; used in OakSpeech

        # 	db TX_SOUND_CRY_PIDGEOT,          PIDGEOT  ; used in SaffronCityPidgeotText

        # 	db TX_SOUND_CRY_DEWGONG,          DEWGONG  ; unused

        # 

        # LABEL: TextCommand_DOTS:
        # ; wait for button press or 30 frames while printing "…"s

        # Stack operation: pop hl
        self.A = [hli]
        self.D = self.A
        # Stack operation: push hl
        self.H = self.B
        self.L = self.C
        # 

        # .loop

        self.A = "…"
        # 	ld [hli], a

        # Stack operation: push de
        # self.Joypad()
        # Stack operation: pop de
        # 	ldh a, [hJoyHeld] ; joypad state

        self.A = self.A & PAD_A | PAD_B
        # Jump to nz, .next  #  if so, skip the delay
        self.C = 10
        # self.DelayFrames()
        # .next

        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .loop
        # 

        self.B = self.H
        self.C = self.L
        # Stack operation: pop hl
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_WAIT_BUTTON:
        # ; wait for button press; don't show arrow

        # Stack operation: push bc
        # self.ManualTextScroll()
        # Stack operation: pop bc
        # Stack operation: pop hl
        # Jump to NextTextCommand
        # 

        # LABEL: TextCommand_FAR:
        # ; write text from a different bank (little endian)

        # Stack operation: pop hl
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        # 

        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        # 

        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # 

        # Stack operation: push hl
        self.L = self.E
        self.H = self.D
        # self.TextCommandProcessor()
        # Stack operation: pop hl
        # 

        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Jump to NextTextCommand
        # 

        # LABEL: TextCommandJumpTable:
        # ; entries correspond to TX_* constants (see macros/scripts/text.asm)

        # 	dw TextCommand_START         ; TX_START

        # 	dw TextCommand_RAM           ; TX_RAM

        # 	dw TextCommand_BCD           ; TX_BCD

        # 	dw TextCommand_MOVE          ; TX_MOVE

        # 	dw TextCommand_BOX           ; TX_BOX

        # 	dw TextCommand_LOW           ; TX_LOW

        # 	dw TextCommand_PROMPT_BUTTON ; TX_PROMPT_BUTTON

        # IF DEF(_DEBUG)

        # 	dw _ContTextNoPause          ; TX_SCROLL

        # ELSE

        # 	dw TextCommand_SCROLL        ; TX_SCROLL

        # ENDC

        # 	dw TextCommand_START_ASM     ; TX_START_ASM

        # 	dw TextCommand_NUM           ; TX_NUM

        # 	dw TextCommand_PAUSE         ; TX_PAUSE

        # 	dw TextCommand_SOUND         ; TX_SOUND_GET_ITEM_1 (also handles other TX_SOUND_* commands)

        # 	dw TextCommand_DOTS          ; TX_DOTS

        # 	dw TextCommand_WAIT_BUTTON   ; TX_WAIT_BUTTON

        # 	; greater TX_* constants are handled directly by NextTextCommand


