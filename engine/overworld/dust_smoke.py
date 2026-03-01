class Z80_engine_overworld_dust_smoke:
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
        # LABEL: AnimateBoulderDust
        self.A = 0x1
        # 	ld [wWhichAnimationOffsets], a ; select the boulder dust offsets

        self.A = [wUpdateSpritesEnabled]
        # Stack operation: push af
        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a

        self.A = %11100100
        # 	ldh [rOBP1], a

        # self.LoadSmokeTileFourTimes()
        # 	farcall WriteCutOrBoulderDustAnimationOAMBlock

        self.C = 8  #  number of steps in animation
        # .loop

        # Stack operation: push bc
        # self.GetMoveBoulderDustFunctionPointer()
        self.BC = .returnAddress
        # Stack operation: push bc
        self.C = 4
        # Jump to hl
        # .returnAddress

        # 	ldh a, [rOBP1]

        # 	xor %01100100

        # 	ldh [rOBP1], a

        # self.Delay3()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Stack operation: pop af
        # 	ld [wUpdateSpritesEnabled], a

        # Jump to LoadPlayerSpriteGraphics
        # 

        # LABEL: GetMoveBoulderDustFunctionPointer
        self.A = [wSpritePlayerStateData1FacingDirection]
        self.HL = MoveBoulderDustFunctionPointerTable
        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        # 	ld [wCoordAdjustmentAmount], a

        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Stack operation: push hl
        self.HL = wShadowOAMSprite36
        self.D = 0x0
        self.HL = (self.HL + DE) & 0xFF
        self.E = self.L
        self.D = self.H
        # Stack operation: pop hl
        return
        # 

        # MACRO boulder_dust_adjust

        # 	db \1, \2 ; coords

        # 	dw \3 ; function

        # ENDM

        # 

        # LABEL: MoveBoulderDustFunctionPointerTable
        # 	boulder_dust_adjust -1, 0, AdjustOAMBlockYPos ; down

        # 	boulder_dust_adjust  1, 0, AdjustOAMBlockYPos ; up

        # 	boulder_dust_adjust  1, 1, AdjustOAMBlockXPos ; left

        # 	boulder_dust_adjust -1, 1, AdjustOAMBlockXPos ; right

        # 

        # LABEL: LoadSmokeTileFourTimes:
        self.HL = vChars1 tile $7c
        self.C = 4
        # .loop

        # Stack operation: push bc
        # Stack operation: push hl
        # self.LoadSmokeTile()
        # Stack operation: pop hl
        self.BC = 1 tiles
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: LoadSmokeTile
        self.DE = SSAnneSmokePuffTile
        # 	lb bc, BANK(SSAnneSmokePuffTile), (SSAnneSmokePuffTileEnd - SSAnneSmokePuffTile) / $10

        # Jump to CopyVideoData
        # 

        # LABEL: SSAnneSmokePuffTile
        # 	INCBIN "gfx/overworld/smoke.2bpp"

        # LABEL: SSAnneSmokePuffTileEnd

