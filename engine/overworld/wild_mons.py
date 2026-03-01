class Z80_engine_overworld_wild_mons:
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
        # LABEL: LoadWildData:
        self.HL = WildDataPointers
        self.A = [wCurMap]
        # 

        # 	; get wild data for current map

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A  #  hl now points to wild data for current map
        self.A = [hli]
        # 	ld [wGrassRate], a

        self.A = self.A & self.A
        # Jump to z, .NoGrassData  #  if no grass data, skip to surfing data
        # Stack operation: push hl
        self.DE = wGrassMons  #  otherwise, load grass data
        self.BC = WILDDATA_LENGTH - 1
        # self.CopyData()
        # Stack operation: pop hl
        self.BC = WILDDATA_LENGTH - 1
        self.HL = (self.HL + BC) & 0xFF
        # .NoGrassData

        self.A = [hli]
        # 	ld [wWaterRate], a

        self.A = self.A & self.A
        # 	ret z        ; if no water data, we're done

        self.DE = wWaterMons  #  otherwise, load surfing data
        self.BC = WILDDATA_LENGTH - 1
        # Jump to CopyData
        # 

        # INCLUDE "data/wild/grass_water.asm"


