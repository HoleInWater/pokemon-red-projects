class Z80_engine_events_diploma:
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
        # DEF CIRCLE_TILE_ID EQU $70

        # 

        # LABEL: DisplayDiploma:
        # self.SaveScreenTilesToBuffer2()
        # self.GBPalWhiteOutWithDelay3()
        # self.ClearScreen()
        self.A = 0
        # 	ld [wUpdateSpritesEnabled], a

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # self.DisableLCD()
        self.HL = CircleTile
        self.DE = vChars2 tile CIRCLE_TILE_ID
        self.BC = 0x10
        self.A = BANK(CircleTile)
        # self.FarCopyData2()
        # 	hlcoord 0, 0

        # 	lb bc, 16, 18

        # 	predef Diploma_TextBoxBorder

        # 

        self.HL = DiplomaTextPointersAndCoords
        self.C = 0x5
        # .placeTextLoop

        # Stack operation: push bc
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        # Stack operation: push hl
        self.H = [hl]
        self.L = self.A
        # self.PlaceString()
        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .placeTextLoop
        # 	hlcoord 10, 4

        self.DE = wPlayerName
        # self.PlaceString()
        # 	farcall DrawPlayerCharacter

        # 

        # ; Move the player 33 pixels right and set the priority bit so he appears

        # ; behind the background layer.

        self.HL = wShadowOAMSprite00XCoord
        # 	lb bc, $80, $28

        # .adjustPlayerGfxLoop

        self.A = [hl]  #  X
        # 	add 33

        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = self.B
        # 	ld [hli], a ; attributes

        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .adjustPlayerGfxLoop
        # 

        # self.EnableLCD()
        # 	farcall LoadTrainerInfoTextBoxTiles

        self.B = SET_PAL_GENERIC
        # self.RunPaletteCommand()
        # self.Delay3()
        # self.GBPalNormal()
        self.A = 0x90
        # 	ldh [rOBP0], a

        # self.WaitForTextScrollButtonPress()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.GBPalWhiteOutWithDelay3()
        # self.RestoreScreenTilesAndReloadTilePatterns()
        # self.Delay3()
        # Jump to GBPalNormal
        # 

        # LABEL: UnusedPlayerNameLengthFunc
        # ; Unused function that does a calculation involving the length of the player's

        # ; name.

        self.HL = wPlayerName
        # 	lb bc, $ff, $00

        # .loop

        self.A = [hli]
        # Compare A with "@"
        # 	ret z

        self.C = (self.C - 1) & 0xFF
        # Jump to .loop
        # 

        # MACRO diploma_text

        # 	dw \3

        # 	dwcoord \1, \2

        # ENDM

        # 

        # LABEL: DiplomaTextPointersAndCoords
        # 	; x, y, text

        # 	diploma_text  5,  2, DiplomaText

        # 	diploma_text  3,  4, DiplomaPlayer

        # 	diploma_text 15,  4, DiplomaEmptyText

        # 	diploma_text  2,  6, DiplomaCongrats

        # 	diploma_text  9, 16, DiplomaGameFreak

        # 

        # LABEL: DiplomaText
        # 	db CIRCLE_TILE_ID, "Diploma", CIRCLE_TILE_ID, "@"

        # 

        # LABEL: DiplomaPlayer
        # 	db "Player@"

        # 

        # LABEL: DiplomaEmptyText
        # 	db "@"

        # 

        # LABEL: DiplomaCongrats
        # 	db   "Congrats! This"

        # 	next "diploma certifies"

        # 	next "that you have"

        # 	next "completed your"

        # 	next "#DEX.@"

        # 

        # LABEL: DiplomaGameFreak
        # 	db "GAME FREAK@"


