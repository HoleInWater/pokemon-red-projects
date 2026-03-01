class Z80_ram:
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
        # INCLUDE "macros/ram.asm"

        # 

        # 

        # INCLUDE "ram/vram.asm"

        # INCLUDE "ram/wram.asm"

        # INCLUDE "ram/sram.asm"

        # INCLUDE "ram/hram.asm"


