class Z80_home_header:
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
        # ; rst vectors (unused)

        # 

        # SECTION "rst0", ROM0[$0000]

        # 	rst $38

        # 

        # 	ds $08 - @, 0 ; unused

        # 

        # SECTION "rst8", ROM0[$0008]

        # 	rst $38

        # 

        # 	ds $10 - @, 0 ; unused

        # 

        # SECTION "rst10", ROM0[$0010]

        # 	rst $38

        # 

        # 	ds $18 - @, 0 ; unused

        # 

        # SECTION "rst18", ROM0[$0018]

        # 	rst $38

        # 

        # 	ds $20 - @, 0 ; unused

        # 

        # SECTION "rst20", ROM0[$0020]

        # 	rst $38

        # 

        # 	ds $28 - @, 0 ; unused

        # 

        # SECTION "rst28", ROM0[$0028]

        # 	rst $38

        # 

        # 	ds $30 - @, 0 ; unused

        # 

        # SECTION "rst30", ROM0[$0030]

        # 	rst $38

        # 

        # 	ds $38 - @, 0 ; unused

        # 

        # SECTION "rst38", ROM0[$0038]

        # 	rst $38

        # 

        # 	ds $40 - @, 0 ; unused

        # 

        # 

        # ; Game Boy hardware interrupts

        # 

        # SECTION "vblank", ROM0[$0040]

        # Jump to VBlank
        # 

        # 	ds $48 - @, 0 ; unused

        # 

        # SECTION "lcd", ROM0[$0048]

        # 	rst $38

        # 

        # 	ds $50 - @, 0 ; unused

        # 

        # SECTION "timer", ROM0[$0050]

        # Jump to Timer
        # 

        # 	ds $58 - @, 0 ; unused

        # 

        # SECTION "serial", ROM0[$0058]

        # Jump to Serial
        # 

        # 	ds $60 - @, 0 ; unused

        # 

        # SECTION "joypad", ROM0[$0060]

        # 	reti

        # 

        # 

        # SECTION "Header", ROM0[$0100]

        # 

        # LABEL: Start:
        # ; Nintendo requires all Game Boy ROMs to begin with a nop ($00) and a jp ($C3)

        # ; to the starting address.

        # 	nop

        # Jump to _Start
        # 

        # ; The Game Boy cartridge header data is patched over by rgbfix.

        # ; This makes sure it doesn't get used for anything else.

        # 

        # 	ds $0150 - @

        # 

        # ENDSECTION


