class Z80_engine_battle_scale_sprites:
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
        # ; scales both uncompressed sprite chunks by two in every dimension (creating 2x2 output pixels per input pixel)

        # ; assumes that input sprite chunks are 4x4 tiles, and the rightmost and bottommost 4 pixels will be ignored

        # ; resulting in a 7*7 tile output sprite chunk

        # LABEL: ScaleSpriteByTwo
        self.DE = sSpriteBuffer1 + (4*4*8) - 5  #  last byte of input data, last 4 rows already skipped
        self.HL = sSpriteBuffer0 + SPRITEBUFFERSIZE - 1  #  end of destination buffer
        # self.ScaleLastSpriteColumnByTwo()  #  last tile column is special case
        # self.ScaleFirstThreeSpriteColumnsByTwo()  #  scale first 3 tile columns
        self.DE = sSpriteBuffer2 + (4*4*8) - 5  #  last byte of input data, last 4 rows already skipped
        self.HL = sSpriteBuffer1 + SPRITEBUFFERSIZE - 1  #  end of destination buffer
        # self.ScaleLastSpriteColumnByTwo()  #  last tile column is special case
        # 

        # LABEL: ScaleFirstThreeSpriteColumnsByTwo
        self.B = 0x3  #  3 tile columns
        # .columnLoop

        self.C = 4*8 - 4  #  $1c, 4 tiles minus 4 unused rows
        # .columnInnerLoop

        # Stack operation: push bc
        self.A = [de]
        self.BC = -(7*8)+1  #  -$37, scale lower nybble and seek to previous output column
        # self.ScalePixelsByTwo()
        self.A = [de]
        self.DE = (self.DE - 1) & 0xFF
        # 	swap a

        self.BC = 7*8+1-2  #  $37, scale upper nybble and seek back to current output column and to the next 2 rows
        # self.ScalePixelsByTwo()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .columnInnerLoop
        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.A = self.B
        self.BC = -7*8  #  -$38, skip one output column (which has already been written along with the current one)
        self.HL = (self.HL + BC) & 0xFF
        self.B = self.A
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .columnLoop
        return
        # 

        # LABEL: ScaleLastSpriteColumnByTwo
        self.A = 4*8 - 4  #  $1c, 4 tiles minus 4 unused rows
        # 	ldh [hSpriteInterlaceCounter], a

        self.BC = -1
        # .columnInnerLoop

        self.A = [de]
        self.DE = (self.DE - 1) & 0xFF
        # 	swap a                    ; only high nybble contains information

        # self.ScalePixelsByTwo()
        # 	ldh a, [hSpriteInterlaceCounter]

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hSpriteInterlaceCounter], a

        # Jump to nz, .columnInnerLoop
        self.DE = (self.DE - 1) & 0xFF  #  skip last 4 rows of new column
        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        return
        # 

        # ; scales the given 4 bits in a (4x1 pixels) to 2 output bytes (8x2 pixels)

        # ; hl: destination pointer

        # ; bc: destination pointer offset (added after the two bytes have been written)

        # LABEL: ScalePixelsByTwo
        # Stack operation: push hl
        self.A = self.A & $F
        self.HL = DuplicateBitsTable
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.A = [hl]
        # Stack operation: pop hl
        # 	ld [hld], a  ; write output byte twice to make it 2 pixels high

        # 	ld [hl], a

        self.HL = (self.HL + BC) & 0xFF  #  add offset
        return
        # 

        # ; repeats each input bit twice, e.g. DuplicateBitsTable[%0101] = %00110011

        # LABEL: DuplicateBitsTable
        # FOR n, 16

        # 	db (n & 1) * 3 + (n & 2) * 6 + (n & 4) * 12 + (n & 8) * 24

        # ENDR


