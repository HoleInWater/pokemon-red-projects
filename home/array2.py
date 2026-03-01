class Z80_home_array2:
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
        # LABEL: CallFunctionInTable:
        # ; Call function a in jumptable hl.

        # ; de is not preserved.

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = .returnAddress
        # Stack operation: push de
        # Jump to hl
        # .returnAddress

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # LABEL: IsInArray:
        # ; Search an array at hl for the value in a.

        # ; Entry size is de bytes.

        # ; Return count b and carry if found.

        self.B = 0
        # 

        # LABEL: IsInRestOfArray:
        self.C = self.A
        # .loop

        self.A = [hl]
        # Compare A with -1
        # Jump to z, .notfound
        # Compare A with c
        # Jump to z, .found
        self.B = (self.B + 1) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        # Jump to .loop
        # 

        # .notfound

        self.A = self.A & self.A
        return
        # 

        # .found

        # 	scf

        return

