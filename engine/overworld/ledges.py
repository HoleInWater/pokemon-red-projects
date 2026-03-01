class Z80_engine_overworld_ledges:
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
        # LABEL: HandleLedges:
        self.A = [wMovementFlags]
        # 	bit BIT_LEDGE_OR_FISHING, a

        # 	ret nz

        self.A = [wCurMapTileset]
        self.A = self.A & self.A  #  OVERWORLD
        # 	ret nz

        # 	predef GetTileAndCoordsInFrontOfPlayer

        self.A = [wSpritePlayerStateData1FacingDirection]
        self.B = self.A
        # 	lda_coord 8, 9

        self.C = self.A
        self.A = [wTileInFrontOfPlayer]
        self.D = self.A
        self.HL = LedgeTiles
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # 	ret z

        # Compare A with b
        # Jump to nz, .nextLedgeTile1
        self.A = [hli]
        # Compare A with c
        # Jump to nz, .nextLedgeTile2
        self.A = [hli]
        # Compare A with d
        # Jump to nz, .nextLedgeTile3
        self.A = [hl]
        self.E = self.A
        # Jump to .foundMatch
        # .nextLedgeTile1

        self.HL = (self.HL + 1) & 0xFF
        # .nextLedgeTile2

        self.HL = (self.HL + 1) & 0xFF
        # .nextLedgeTile3

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .foundMatch

        # 	ldh a, [hJoyHeld]

        self.A = self.A & self.E
        # 	ret z

        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.HL = wMovementFlags
        # 	set BIT_LEDGE_OR_FISHING, [hl]

        # self.StartSimulatingJoypadStates()
        self.A = self.E
        # 	ld [wSimulatedJoypadStatesEnd], a

        # 	ld [wSimulatedJoypadStatesEnd + 1], a

        self.A = 0x2
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.LoadHoppingShadowOAM()
        self.A = SFX_LEDGE
        # self.PlaySound()
        return
        # 

        # INCLUDE "data/tilesets/ledge_tiles.asm"

        # 

        # LABEL: LoadHoppingShadowOAM
        self.HL = vChars1 tile $7f
        self.DE = LedgeHoppingShadow
        # 	lb bc, BANK(LedgeHoppingShadow), (LedgeHoppingShadowEnd - LedgeHoppingShadow) / $8

        # self.CopyVideoDataDouble()
        self.A = 0x9
        # 	lb bc, $54, $48 ; b, c = y, x coordinates of shadow

        self.DE = LedgeHoppingShadowOAMBlock
        # self.WriteOAMBlock()
        return
        # 

        # LABEL: LedgeHoppingShadow
        # 	INCBIN "gfx/overworld/shadow.1bpp"

        # LABEL: LedgeHoppingShadowEnd
        # 

        # LABEL: LedgeHoppingShadowOAMBlock
        # ; tile ID, attributes

        # 	db $ff, OAM_PAL1

        # 	db $ff, OAM_XFLIP

        # 	db $ff, OAM_YFLIP

        # 	db $ff, OAM_XFLIP | OAM_YFLIP


