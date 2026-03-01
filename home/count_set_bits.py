class Z80_home_count_set_bits:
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
        # ; function to count how many bits are set in a string of bytes

        # ; INPUT:

        # ; hl = address of string of bytes

        # ; b = length of string of bytes

        # ; OUTPUT:

        # ; [wNumSetBits] = number of set bits

        # LABEL: CountSetBits:
        self.C = 0
        # .loop

        self.A = [hli]
        self.E = self.A
        self.D = 8
        # .innerLoop ; count how many bits are set in the current byte

        # 	srl e

        self.A = 0
        # 	adc c

        self.C = self.A
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .innerLoop
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        self.A = self.C
        # 	ld [wNumSetBits], a

        return

