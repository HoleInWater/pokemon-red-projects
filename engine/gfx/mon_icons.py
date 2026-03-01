class Z80_engine_gfx_mon_icons:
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
        # LABEL: AnimatePartyMon_ForceSpeed1
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        self.B = self.A
        self.A = (self.A + 1) & 0xFF
        # Jump to GetAnimationSpeed
        # 

        # ; wPartyMenuHPBarColors contains the party mon's health bar colors

        # ; 0: green

        # ; 1: yellow

        # ; 2: red

        # LABEL: AnimatePartyMon:
        self.HL = wPartyMenuHPBarColors
        self.A = [wCurrentMenuItem]
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 

        # LABEL: GetAnimationSpeed
        self.C = self.A
        self.HL = PartyMonSpeeds
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wOnSGB]
        # 	xor $1

        # 	add [hl]

        self.C = self.A
        # 	add a

        self.B = self.A
        self.A = [wAnimCounter]
        self.A = self.A & self.A
        # Jump to z, .resetSprites
        # Compare A with c
        # Jump to z, .animateSprite
        # .incTimer

        self.A = (self.A + 1) & 0xFF
        # Compare A with b
        # Jump to nz, .skipResetTimer
        self.A = 0  #  reset timer
        # .skipResetTimer

        # 	ld [wAnimCounter], a

        # Jump to DelayFrame
        # .resetSprites

        # Stack operation: push bc
        self.HL = wMonPartySpritesSavedOAM
        self.DE = wShadowOAM
        self.BC = 0x60
        # self.CopyData()
        # Stack operation: pop bc
        self.A = 0
        # Jump to .incTimer
        # .animateSprite

        # Stack operation: push bc
        self.HL = wShadowOAMSprite00TileID
        self.BC = 0x10
        self.A = [wCurrentMenuItem]
        # self.AddNTimes()
        self.C = ICONOFFSET
        self.A = [hl]
        # Compare A with ICON_BALL << 2
        # Jump to z, .editCoords
        # Compare A with ICON_HELIX << 2
        # Jump to nz, .editTileIDS
        # ; ICON_BALL and ICON_HELIX only shake up and down

        # .editCoords

        self.HL = (self.HL - 1) & 0xFF
        self.HL = (self.HL - 1) & 0xFF  #  dec hl to the OAM y coord
        self.C = 0x1  #  amount to increase the y coord by
        # ; otherwise, load a second sprite frame

        # .editTileIDS

        self.B = 0x4
        self.DE = 0x4
        # .loop

        self.A = [hl]
        # 	add c

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # Stack operation: pop bc
        self.A = self.C
        # Jump to .incTimer
        # 

        # ; Party mon animations cycle between 2 frames.

        # ; The members of the PartyMonSpeeds array specify the number of V-blanks

        # ; that each frame lasts for green HP, yellow HP, and red HP in order.

        # ; On the naming screen, the yellow HP speed is always used.

        # LABEL: PartyMonSpeeds
        # 	db 5, 16, 32

        # 

        # LABEL: LoadMonPartySpriteGfx
        # ; Load mon party sprite tile patterns into VRAM during V-blank.

        self.HL = MonPartySpritePointers
        self.A = 0x1c
        # 

        # LABEL: LoadAnimSpriteGfx
        # ; Load animated sprite tile patterns into VRAM during V-blank. hl is the address

        # ; of an array of structures that contain arguments for CopyVideoData and a is

        # ; the number of structures in the array.

        self.BC = 0x0
        # .loop

        # Stack operation: push af
        # Stack operation: push bc
        # Stack operation: push hl
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        self.C = self.A
        self.A = [hli]
        self.B = self.A
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # self.CopyVideoData()
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.A = 0x6
        # 	add c

        self.C = self.A
        # Stack operation: pop af
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: LoadMonPartySpriteGfxWithLCDDisabled
        # ; Load mon party sprite tile patterns into VRAM immediately by disabling the

        # ; LCD.

        # self.DisableLCD()
        self.HL = MonPartySpritePointers
        self.A = 0x1c
        self.BC = 0x0
        # .loop

        # Stack operation: push af
        # Stack operation: push bc
        # Stack operation: push hl
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        # Stack operation: push de
        self.A = [hli]
        self.C = self.A
        # 	swap c

        self.B = 0x0
        self.A = [hli]
        self.E = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.D = [hl]
        # Stack operation: pop hl
        # self.FarCopyData2()
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.A = 0x6
        # 	add c

        self.C = self.A
        # Stack operation: pop af
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        # Jump to EnableLCD
        # 

        # INCLUDE "data/icon_pointers.asm"

        # 

        # LABEL: WriteMonPartySpriteOAMByPartyIndex
        # ; Write OAM blocks for the party mon in [hPartyMonIndex].

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	ldh a, [hPartyMonIndex]

        self.HL = wPartySpecies
        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        # self.GetPartyMonSpriteID()
        # 	ld [wOAMBaseTile], a

        # self.WriteMonPartySpriteOAM()
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # LABEL: WriteMonPartySpriteOAMBySpecies
        # ; Write OAM blocks for the party sprite of the species in

        # ; [wMonPartySpriteSpecies].

        self.A = 0
        # 	ldh [hPartyMonIndex], a

        self.A = [wMonPartySpriteSpecies]
        # self.GetPartyMonSpriteID()
        # 	ld [wOAMBaseTile], a

        # Jump to WriteMonPartySpriteOAM
        # 

        # LABEL: UnusedPartyMonSpriteFunction
        # ; This function is unused and doesn't appear to do anything useful. It looks

        # ; like it may have been intended to load the tile patterns and OAM data for

        # ; the mon party sprite associated with the species in [wCurPartySpecies].

        # ; However, its calculations are off and it loads garbage data.

        self.A = [wCurPartySpecies]
        # self.GetPartyMonSpriteID()
        # Stack operation: push af
        self.HL = vSprites tile $00
        # self..LoadTilePatterns()
        # Stack operation: pop af
        # 	add $54

        self.HL = vSprites tile $04
        # self..LoadTilePatterns()
        self.A = 0
        # 	ld [wMonPartySpriteSpecies], a

        # Jump to WriteMonPartySpriteOAMBySpecies
        # 

        # .LoadTilePatterns

        # Stack operation: push hl
        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = MonPartySpritePointers
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        self.C = self.A
        self.A = [hli]
        self.B = self.A
        # Stack operation: pop hl
        # Jump to CopyVideoData
        # 

        # LABEL: WriteMonPartySpriteOAM
        # ; Write the OAM blocks for the first animation frame into the OAM buffer and

        # ; make a copy at wMonPartySpritesSavedOAM.

        # Stack operation: push af
        self.C = 0x10
        self.H = HIGH(wShadowOAM)
        # 	ldh a, [hPartyMonIndex]

        # 	swap a

        self.L = self.A
        # 	add $10

        self.B = self.A
        # Stack operation: pop af
        # Compare A with ICON_HELIX << 2
        # Jump to z, .helix
        # self.WriteSymmetricMonPartySpriteOAM()
        # Jump to .makeCopy
        # .helix

        # self.WriteAsymmetricMonPartySpriteOAM()
        # ; Make a copy of the OAM buffer with the first animation frame written so that

        # ; we can flip back to it from the second frame by copying it back.

        # .makeCopy

        self.HL = wShadowOAM
        self.DE = wMonPartySpritesSavedOAM
        self.BC = 0x60
        # Jump to CopyData
        # 

        # LABEL: GetPartyMonSpriteID
        # 	ld [wPokedexNum], a

        # 	predef IndexToPokedex

        self.A = [wPokedexNum]
        self.C = self.A
        self.A = (self.A - 1) & 0xFF
        # 	srl a

        self.HL = MonPartyData
        self.E = self.A
        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        # 	bit 0, c ; even or odd?

        # Jump to nz, .skipSwap
        # 	swap a ; use lower nybble if pokedex num is even

        # .skipSwap

        self.A = self.A & $F0
        # 	srl a ; value == ICON constant << 2

        # 	srl a

        return
        # 

        # INCLUDE "data/pokemon/menu_icons.asm"

        # 

        # DEF INC_FRAME_1 EQUS "0, $20"

        # DEF INC_FRAME_2 EQUS "$20, $20"

        # 

        # BugIconFrame1:       INCBIN "gfx/icons/bug.2bpp",       INC_FRAME_1

        # PlantIconFrame1:     INCBIN "gfx/icons/plant.2bpp",     INC_FRAME_1

        # BugIconFrame2:       INCBIN "gfx/icons/bug.2bpp",       INC_FRAME_2

        # PlantIconFrame2:     INCBIN "gfx/icons/plant.2bpp",     INC_FRAME_2

        # SnakeIconFrame1:     INCBIN "gfx/icons/snake.2bpp",     INC_FRAME_1

        # QuadrupedIconFrame1: INCBIN "gfx/icons/quadruped.2bpp", INC_FRAME_1

        # SnakeIconFrame2:     INCBIN "gfx/icons/snake.2bpp",     INC_FRAME_2

        # QuadrupedIconFrame2: INCBIN "gfx/icons/quadruped.2bpp", INC_FRAME_2

        # 

        # TradeBubbleIconGFX:  INCBIN "gfx/trade/bubble.2bpp"


