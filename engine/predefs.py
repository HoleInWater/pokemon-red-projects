class Z80_engine_predefs:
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
        # LABEL: GetPredefPointer:
        # ; Back up the contents of the registers (hl, de, bc).

        # ; Then put the bank and address of predef

        # ; wPredefID in [wPredefBank] and hl.

        # 

        self.A = self.H
        # 	ld [wPredefHL], a

        self.A = self.L
        # 	ld [wPredefHL + 1], a

        # 

        self.HL = wPredefDE
        self.A = self.D
        # 	ld [hli], a

        self.A = self.E
        # 	ld [hli], a

        # 

        # 	ASSERT wPredefDE + 2 == wPredefBC

        self.A = self.B
        # 	ld [hli], a

        # 	ld [hl], c

        # 

        self.HL = PredefPointers
        self.DE = 0
        # 

        self.A = [wPredefID]
        self.E = self.A
        # 	add a

        # 	add e

        self.E = self.A
        # Jump to nc, .nocarry
        self.D = (self.D + 1) & 0xFF
        # 

        # .nocarry

        self.HL = (self.HL + DE) & 0xFF
        self.D = self.H
        self.E = self.L
        # 

        # 	; get bank of predef routine

        self.A = [de]
        # 	ld [wPredefBank], a

        # 

        # 	; get pointer

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.L = self.A
        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.H = self.A
        # 

        return
        # 

        # INCLUDE "data/predef_pointers.asm"


