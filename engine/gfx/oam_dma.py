class Z80_engine_gfx_oam_dma:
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
        # LABEL: WriteDMACodeToHRAM:
        # ; Since no other memory is available during OAM DMA,

        # ; DMARoutine is copied to HRAM and executed there.

        self.C = LOW(hDMARoutine)
        self.B = DMARoutine.End - DMARoutine
        self.HL = DMARoutine
        # .copy

        self.A = [hli]
        # 	ldh [c], a

        self.C = (self.C + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .copy
        return
        # 

        # LABEL: DMARoutine
        # LOAD "OAM DMA", HRAM

        # LABEL: hDMARoutine:
        # 	; initiate DMA

        self.A = HIGH(wShadowOAM)
        # 	ldh [rDMA], a

        # 	; wait for DMA to finish

        self.A = 0x28
        # .wait

        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .wait
        return
        # ENDL

        # LABEL: .End

