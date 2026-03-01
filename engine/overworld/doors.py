class Z80_engine_overworld_doors:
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
        # ; returns whether the player is standing on a door tile in carry

        # LABEL: IsPlayerStandingOnDoorTile
        # Stack operation: push de
        self.HL = DoorTileIDPointers
        self.A = [wCurMapTileset]
        self.DE = 0x3
        # self.IsInArray()
        # Stack operation: pop de
        # Jump to nc, .notStandingOnDoor
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # 	lda_coord 8, 9 ; a = lower left background tile under player's sprite

        self.B = self.A
        # .loop

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .notStandingOnDoor
        # Compare A with b
        # Jump to nz, .loop
        # 	scf

        return
        # .notStandingOnDoor

        self.A = self.A & self.A
        return
        # 

        # INCLUDE "data/tilesets/door_tile_ids.asm"


