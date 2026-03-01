class Z80_engine_overworld_cut2:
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
        # LABEL: AnimCut
        self.A = [wCutTile]
        # Compare A with $52
        # Jump to z, .grass
        self.C = 0x8
        # .cutTreeLoop

        # Stack operation: push bc
        self.HL = wShadowOAMSprite36XCoord
        self.A = 1
        # 	ld [wCoordAdjustmentAmount], a

        self.C = 2
        # self.AdjustOAMBlockXPos2()
        self.HL = wShadowOAMSprite38XCoord
        self.A = -1
        # 	ld [wCoordAdjustmentAmount], a

        self.C = 2
        # self.AdjustOAMBlockXPos2()
        # 	ldh a, [rOBP1]

        # 	xor $64

        # 	ldh [rOBP1], a

        # self.DelayFrame()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .cutTreeLoop
        return
        # .grass

        self.C = 2
        # .cutGrassLoop

        # Stack operation: push bc
        self.C = 0x8
        # self.AnimCutGrass_UpdateOAMEntries()
        # self.AnimCutGrass_SwapOAMEntries()
        self.C = 0x8
        # self.AnimCutGrass_UpdateOAMEntries()
        # self.AnimCutGrass_SwapOAMEntries()
        self.HL = wShadowOAMSprite36YCoord
        self.A = 2
        # 	ld [wCoordAdjustmentAmount], a

        self.C = 4
        # self.AdjustOAMBlockYPos2()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .cutGrassLoop
        return
        # 

        # LABEL: AnimCutGrass_UpdateOAMEntries
        # Stack operation: push bc
        self.HL = wShadowOAMSprite36XCoord
        self.A = 1
        # 	ld [wCoordAdjustmentAmount], a

        self.C = 1
        # self.AdjustOAMBlockXPos2()
        self.HL = wShadowOAMSprite37XCoord
        self.A = 2
        # 	ld [wCoordAdjustmentAmount], a

        self.C = 1
        # self.AdjustOAMBlockXPos2()
        self.HL = wShadowOAMSprite38XCoord
        self.A = -2
        # 	ld [wCoordAdjustmentAmount], a

        self.C = 1
        # self.AdjustOAMBlockXPos2()
        self.HL = wShadowOAMSprite39XCoord
        self.A = -1
        # 	ld [wCoordAdjustmentAmount], a

        self.C = 1
        # self.AdjustOAMBlockXPos2()
        # 	ldh a, [rOBP1]

        # 	xor $64

        # 	ldh [rOBP1], a

        # self.DelayFrame()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, AnimCutGrass_UpdateOAMEntries
        return
        # 

        # LABEL: AnimCutGrass_SwapOAMEntries
        self.HL = wShadowOAMSprite36
        self.DE = wBuffer
        self.BC = 0x8
        # self.CopyData()
        self.HL = wShadowOAMSprite38
        self.DE = wShadowOAMSprite36
        self.BC = 0x8
        # self.CopyData()
        self.HL = wBuffer
        self.DE = wShadowOAMSprite38
        self.BC = 0x8
        # Jump to CopyData

