class Z80_engine_overworld_spinners:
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
        # LABEL: LoadSpinnerArrowTiles:
        self.A = [wSpritePlayerStateData1ImageIndex]
        # 	srl a

        # 	srl a

        self.HL = SpinnerPlayerFacingDirections
        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wSpritePlayerStateData1ImageIndex], a

        self.A = [wCurMapTileset]
        # Compare A with FACILITY
        self.HL = FacilitySpinnerArrows
        # Jump to z, .gotSpinnerArrows
        self.HL = GymSpinnerArrows
        # .gotSpinnerArrows

        self.A = [wSimulatedJoypadStatesIndex]
        # 	bit 0, a ; even or odd?

        # Jump to nz, .alternateGraphics
        self.DE = 6 * 4
        self.HL = (self.HL + DE) & 0xFF
        # .alternateGraphics

        self.A = 0x4
        self.BC = 0x0
        # .loop

        # Stack operation: push af
        # Stack operation: push hl
        # Stack operation: push bc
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
        # Stack operation: pop bc
        self.A = 0x6
        # 	add c

        self.C = self.A
        # Stack operation: pop hl
        # Stack operation: pop af
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # INCLUDE "data/tilesets/spinner_tiles.asm"

        # 

        # LABEL: SpinnerPlayerFacingDirections
        # ; This isn't the order of the facing directions.  Rather, it's a list of

        # ; the facing directions that come next. For example, when the player is

        # ; facing down (00), the next facing direction is left (08).

        # 	db $08 ; down -> left

        # 	db $0C ; up -> right

        # 	db $04 ; left -> up

        # 	db $00 ; right -> down

        # 

        # ; these tiles are the animation for the tiles that push the player in dungeons like Rocket HQ

        # LABEL: SpinnerArrowAnimTiles
        # 	INCBIN "gfx/overworld/spinners.2bpp"


