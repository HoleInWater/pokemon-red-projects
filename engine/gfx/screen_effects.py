class Z80_engine_gfx_screen_effects:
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
        # ; b = new color for BG color 0 (usually white) for 4 frames

        # LABEL: ChangeBGPalColor0_4Frames
        # self.GetPredefRegisters()
        # 	ldh a, [rBGP]

        self.A = self.A | self.B
        # 	ldh [rBGP], a

        self.C = 4
        # self.DelayFrames()
        # 	ldh a, [rBGP]

        self.A = self.A & %11111100
        # 	ldh [rBGP], a

        return
        # 

        # LABEL: PredefShakeScreenVertically
        # ; Moves the window down and then back in a sequence of progressively smaller

        # ; numbers of pixels, starting at b.

        # self.GetPredefRegisters()
        self.A = 1
        # 	ld [wDisableVBlankWYUpdate], a

        self.A = 0
        # .loop

        # 	ldh [hMutateWY], a

        # self..MutateWY()
        # self..MutateWY()
        self.B = (self.B - 1) & 0xFF
        self.A = self.B
        # Jump to nz, .loop
        self.A = 0
        # 	ld [wDisableVBlankWYUpdate], a

        return
        # 

        # .MutateWY

        # 	ldh a, [hMutateWY]

        # 	xor b

        # 	ldh [hMutateWY], a

        # 	ldh [rWY], a

        self.C = 3
        # Jump to DelayFrames
        # 

        # LABEL: PredefShakeScreenHorizontally
        # ; Moves the window right and then back in a sequence of progressively smaller

        # ; numbers of pixels, starting at b.

        # self.GetPredefRegisters()
        self.A = 0
        # .loop

        # 	ldh [hMutateWX], a

        # self..MutateWX()
        self.C = 1
        # self.DelayFrames()
        # self..MutateWX()
        self.B = (self.B - 1) & 0xFF
        self.A = self.B
        # Jump to nz, .loop
        # 

        # ; restore normal WX

        self.A = 7
        # 	ldh [rWX], a

        return
        # 

        # .MutateWX

        # 	ldh a, [hMutateWX]

        # 	xor b

        # 	ldh [hMutateWX], a

        # 	bit 7, a ; negative?

        # Jump to z, .skipZeroing
        self.A = 0  #  zero a if it's negative
        # .skipZeroing

        # 	add 7

        # 	ldh [rWX], a

        self.C = 4
        # Jump to DelayFrames

