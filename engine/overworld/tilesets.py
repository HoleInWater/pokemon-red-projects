class Z80_engine_overworld_tilesets:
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
        # LABEL: LoadTilesetHeader
        # self.GetPredefRegisters()
        # Stack operation: push hl
        self.D = 0
        self.A = [wCurMapTileset]
        # 	add a

        # 	add a

        self.B = self.A
        # 	add a

        # 	add b ; a = tileset * 12

        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        self.E = self.A
        self.HL = Tilesets
        self.HL = (self.HL + DE) & 0xFF
        self.DE = wTilesetBank
        self.C = 0xb
        # .copyTilesetHeaderLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .copyTilesetHeaderLoop
        self.A = [hl]
        # 	ldh [hTileAnimations], a

        self.A = 0
        # 	ldh [hMovingBGTilesCounter1], a

        # Stack operation: pop hl
        self.A = [wCurMapTileset]
        # Stack operation: push hl
        # Stack operation: push de
        self.HL = DungeonTilesets
        self.DE = 0x1
        # self.IsInArray()
        # Stack operation: pop de
        # Stack operation: pop hl
        # Jump to c, .dungeon
        self.A = [wCurMapTileset]
        self.B = self.A
        # 	ldh a, [hPreviousTileset]

        # Compare A with b
        # Jump to z, .done
        # .dungeon

        self.A = [wDestinationWarpID]
        # Compare A with $ff
        # Jump to z, .done
        # self.LoadDestinationWarpPosition()
        self.A = [wYCoord]
        self.A = self.A & $1
        # 	ld [wYBlockCoord], a

        self.A = [wXCoord]
        self.A = self.A & $1
        # 	ld [wXBlockCoord], a

        # .done

        return
        # 

        # INCLUDE "data/tilesets/dungeon_tilesets.asm"

        # 

        # INCLUDE "data/tilesets/tileset_headers.asm"


