class Z80_engine_movie_splash:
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
        # LABEL: LoadShootingStarGraphics
        self.A = 0xf9
        # 	ldh [rOBP0], a

        self.A = 0xa4
        # 	ldh [rOBP1], a

        self.DE = MoveAnimationTiles1 tile 3  #  star tile (top left quadrant)
        self.HL = vChars1 tile $20
        # 	lb bc, BANK(MoveAnimationTiles1), 1

        # self.CopyVideoData()
        self.DE = MoveAnimationTiles1 tile 19  #  star tile (bottom left quadrant)
        self.HL = vChars1 tile $21
        # 	lb bc, BANK(MoveAnimationTiles1), 1

        # self.CopyVideoData()
        self.DE = FallingStar
        self.HL = vChars1 tile $22
        # 	lb bc, BANK(FallingStar), (FallingStarEnd - FallingStar) / $10

        # self.CopyVideoData()
        self.HL = GameFreakLogoOAMData
        self.DE = wShadowOAMSprite24
        self.BC = GameFreakLogoOAMDataEnd - GameFreakLogoOAMData
        # self.CopyData()
        self.HL = GameFreakShootingStarOAMData
        self.DE = wShadowOAM
        self.BC = GameFreakShootingStarOAMDataEnd - GameFreakShootingStarOAMData
        # Jump to CopyData
        # 

        # LABEL: AnimateShootingStar
        # self.LoadShootingStarGraphics()
        self.A = SFX_SHOOTING_STAR
        # self.PlaySound()
        # 

        # ; Move the big star down and left across the screen.

        self.HL = wShadowOAM
        # 	lb bc, $a0, $4

        # .bigStarLoop

        # Stack operation: push hl
        # Stack operation: push bc
        # .bigStarInnerLoop

        self.A = [hl]  #  Y
        # 	add 4

        # 	ld [hli], a

        self.A = [hl]  #  X
        # 	add -4

        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .bigStarInnerLoop
        self.C = 1
        # self.CheckForUserInterruption()
        # Stack operation: pop bc
        # Stack operation: pop hl
        # 	ret c

        self.A = [hl]
        # Compare A with 80
        # Jump to nz, .next
        # Jump to .bigStarLoop
        # .next

        # Compare A with b
        # Jump to nz, .bigStarLoop
        # 

        # ; Clear big star OAM.

        self.HL = wShadowOAM
        self.C = 4
        self.DE = 4
        # .clearOAMLoop

        # 	ld [hl], 160

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .clearOAMLoop
        # 

        # ; Make Gamefreak logo flash.

        self.B = 3
        # .flashLogoLoop

        self.HL = rOBP0
        # 	rrc [hl]

        # 	rrc [hl]

        self.C = 10
        # self.CheckForUserInterruption()
        # 	ret c

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .flashLogoLoop
        # 

        # ; Copy 24 instances of the small stars OAM data.

        # ; Note that their coordinates put them off-screen.

        self.DE = wShadowOAM
        self.A = 24
        # .initSmallStarsOAMLoop

        # Stack operation: push af
        self.HL = SmallStarsOAM
        self.BC = SmallStarsOAMEnd - SmallStarsOAM
        # self.CopyData()
        # Stack operation: pop af
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .initSmallStarsOAMLoop
        # 

        # ; Animate the small stars falling from the Gamefreak logo.

        self.A = 0
        # 	ld [wMoveDownSmallStarsOAMCount], a

        self.HL = SmallStarsWaveCoordsPointerTable
        self.C = 6
        # .smallStarsLoop

        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        # Stack operation: push bc
        # Stack operation: push hl
        self.HL = wShadowOAMSprite20
        self.C = 4
        # .smallStarsInnerLoop ; introduce new wave of 4 small stars OAM entries

        self.A = [de]
        # Compare A with -1
        # Jump to z, .next2
        # 	ld [hli], a ; Y

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ld [hli], a ; X

        self.DE = (self.DE + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .smallStarsInnerLoop
        self.A = [wMoveDownSmallStarsOAMCount]
        # Compare A with 24
        # Jump to z, .next2
        # 	add 6 ; should be 4, but the extra 2 aren't visible on screen

        # 	ld [wMoveDownSmallStarsOAMCount], a

        # .next2

        # self.MoveDownSmallStars()
        # Stack operation: push af
        # 

        # ; shift the existing OAM entries down to make room for the next wave

        self.HL = wShadowOAMSprite04
        self.DE = wShadowOAM
        self.BC = 0x50
        # self.CopyData()
        # 

        # Stack operation: pop af
        # Stack operation: pop hl
        # Stack operation: pop bc
        # 	ret c

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .smallStarsLoop
        self.A = self.A & self.A
        return
        # 

        # LABEL: SmallStarsOAM
        # 	dbsprite  0,  0,  0,  0, $A2, OAM_PRIO | OAM_PAL1

        # LABEL: SmallStarsOAMEnd
        # 

        # LABEL: SmallStarsWaveCoordsPointerTable
        # 	dw SmallStarsWave1Coords

        # 	dw SmallStarsWave2Coords

        # 	dw SmallStarsWave3Coords

        # 	dw SmallStarsWave4Coords

        # 	dw SmallStarsEmptyWave

        # 	dw SmallStarsEmptyWave

        # 

        # ; The stars that fall from the Gamefreak logo come in 4 waves of 4 OAM entries.

        # ; These arrays contain the Y and X coordinates of each OAM entry.

        # 

        # LABEL: SmallStarsWave1Coords
        # 	db $68, $30

        # 	db $68, $40

        # 	db $68, $58

        # 	db $68, $78

        # LABEL: SmallStarsWave2Coords
        # 	db $68, $38

        # 	db $68, $48

        # 	db $68, $60

        # 	db $68, $70

        # LABEL: SmallStarsWave3Coords
        # 	db $68, $34

        # 	db $68, $4C

        # 	db $68, $54

        # 	db $68, $64

        # LABEL: SmallStarsWave4Coords
        # 	db $68, $3C

        # 	db $68, $5C

        # 	db $68, $6C

        # 	db $68, $74

        # LABEL: SmallStarsEmptyWave
        # 	db -1 ; end

        # 

        # LABEL: MoveDownSmallStars
        self.B = 8
        # .loop

        self.HL = wShadowOAMSprite23
        self.A = [wMoveDownSmallStarsOAMCount]
        self.DE = -4
        self.C = self.A
        # .innerLoop

        # 	inc [hl] ; Y

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        # ; Toggle the palette so that the lower star in the small stars tile blinks in

        # ; and out.

        # 	ldh a, [rOBP1]

        # 	xor %10100000

        # 	ldh [rOBP1], a

        # 

        self.C = 3
        # self.CheckForUserInterruption()
        # 	ret c

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: GameFreakLogoOAMData
        # 	dbsprite 10,  9,  0,  0, $8d, 0

        # 	dbsprite 11,  9,  0,  0, $8e, 0

        # 	dbsprite 10, 10,  0,  0, $8f, 0

        # 	dbsprite 11, 10,  0,  0, $90, 0

        # 	dbsprite 10, 11,  0,  0, $91, 0

        # 	dbsprite 11, 11,  0,  0, $92, 0

        # 	dbsprite  6, 12,  0,  0, $80, 0

        # 	dbsprite  7, 12,  0,  0, $81, 0

        # 	dbsprite  8, 12,  0,  0, $82, 0

        # 	dbsprite  9, 12,  0,  0, $83, 0

        # 	dbsprite 10, 12,  0,  0, $93, 0

        # 	dbsprite 11, 12,  0,  0, $84, 0

        # 	dbsprite 12, 12,  0,  0, $85, 0

        # 	dbsprite 13, 12,  0,  0, $83, 0

        # 	dbsprite 14, 12,  0,  0, $81, 0

        # 	dbsprite 15, 12,  0,  0, $86, 0

        # LABEL: GameFreakLogoOAMDataEnd
        # 

        # LABEL: GameFreakShootingStarOAMData
        # 	dbsprite 20,  0,  0,  0, $a0, OAM_PAL1

        # 	dbsprite 21,  0,  0,  0, $a0, OAM_PAL1 | OAM_XFLIP

        # 	dbsprite 20,  1,  0,  0, $a1, OAM_PAL1

        # 	dbsprite 21,  1,  0,  0, $a1, OAM_PAL1 | OAM_XFLIP

        # LABEL: GameFreakShootingStarOAMDataEnd
        # 

        # LABEL: FallingStar
        # 	INCBIN "gfx/splash/falling_star.2bpp"

        # LABEL: FallingStarEnd

