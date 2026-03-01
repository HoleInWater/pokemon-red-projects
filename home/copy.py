class Z80_home_copy:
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
        # LABEL: FarCopyData:
        # ; Copy bc bytes from a:hl to de.

        # 	ld [wBuffer], a

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = [wBuffer]
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.CopyData()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # LABEL: CopyData:
        # ; Copy bc bytes from hl to de.

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.C
        self.A = self.A | self.B
        # Jump to nz, CopyData
        return

