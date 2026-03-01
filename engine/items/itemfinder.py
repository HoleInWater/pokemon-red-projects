class Z80_engine_items_itemfinder:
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
        # LABEL: HiddenItemNear
        self.HL = HiddenItemCoords
        self.B = 0
        # .loop

        self.DE = 3
        self.A = [wCurMap]
        # self.IsInRestOfArray()
        # 	ret nc ; return if current map has no hidden items

        # Stack operation: push bc
        # Stack operation: push hl
        self.HL = wObtainedHiddenItemsFlags
        self.C = self.B
        self.B = FLAG_TEST
        # 	predef FlagActionPredef

        self.A = self.C
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.B = (self.B + 1) & 0xFF
        self.A = self.A & self.A
        self.HL = (self.HL + 1) & 0xFF
        self.D = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.E = [hl]
        self.HL = (self.HL + 1) & 0xFF
        # Jump to nz, .loop  #  if the item has already been obtained
        # ; check if the item is within 4-5 tiles (depending on the direction of item)

        self.A = [wYCoord]
        # self.Sub5ClampTo0()
        # Compare A with d
        # Jump to nc, .loop
        self.A = [wYCoord]
        # 	add 4

        # Compare A with d
        # Jump to c, .loop
        self.A = [wXCoord]
        # self.Sub5ClampTo0()
        # Compare A with e
        # Jump to nc, .loop
        self.A = [wXCoord]
        # 	add 5

        # Compare A with e
        # Jump to c, .loop
        # 	scf

        return
        # 

        # LABEL: Sub5ClampTo0
        # ; subtract 5 but clamp to 0

        self.A = (self.A - 5) & 0xFF
        # Compare A with $f0
        # 	ret c

        self.A = 0
        return

