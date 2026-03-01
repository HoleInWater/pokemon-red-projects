class Z80_home_pics:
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
        # ; uncompresses the front or back sprite of the specified mon

        # ; assumes the corresponding mon header is already loaded

        # ; hl contains offset to sprite pointer ($b for front or $d for back)

        # LABEL: UncompressMonSprite:
        self.BC = wMonHeader
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        # 	ld [wSpriteInputPtr], a    ; fetch sprite input pointer

        self.A = [hl]
        # 	ld [wSpriteInputPtr+1], a

        # ; define (by index number) the bank that a pokemon's image is in

        # ; index = MEW:             bank $1

        # ; index = FOSSIL_KABUTOPS: bank $B

        # ;       index < $1F:       bank $9 ("Pics 1")

        # ; $1F ≤ index < $4A:       bank $A ("Pics 2")

        # ; $4A ≤ index < $74:       bank $B ("Pics 3")

        # ; $74 ≤ index < $99:       bank $C ("Pics 4")

        # ; $99 ≤ index:             bank $D ("Pics 5")

        self.A = [wCurPartySpecies]
        self.B = self.A
        # Compare A with MEW
        self.A = BANK(MewPicFront)
        # Jump to z, .GotBank
        self.A = self.B
        # Compare A with FOSSIL_KABUTOPS
        self.A = BANK(FossilKabutopsPic)
        # Jump to z, .GotBank
        self.A = self.B
        # Compare A with TANGELA + 1
        self.A = BANK("Pics 1")
        # Jump to c, .GotBank
        self.A = self.B
        # Compare A with MOLTRES + 1
        self.A = BANK("Pics 2")
        # Jump to c, .GotBank
        self.A = self.B
        # Compare A with BEEDRILL + 2
        self.A = BANK("Pics 3")
        # Jump to c, .GotBank
        self.A = self.B
        # Compare A with STARMIE + 1
        self.A = BANK("Pics 4")
        # Jump to c, .GotBank
        self.A = BANK("Pics 5")
        # .GotBank

        # Jump to UncompressSpriteData
        # 

        # ; de: destination location

        # LABEL: LoadMonFrontSprite:
        # Stack operation: push de
        self.HL = wMonHFrontSprite - wMonHeader
        # self.UncompressMonSprite()
        self.HL = wMonHSpriteDim
        self.A = [hli]
        self.C = self.A
        # Stack operation: pop de
        # 	; fall through

        # 

        # ; postprocesses uncompressed sprite chunks to a 2bpp sprite and loads it into video ram

        # ; calculates alignment parameters to place both sprite chunks in the center of the 7*7 tile sprite buffers

        # ; de: destination location

        # ; a,c:  sprite dimensions (in tiles of 8x8 each)

        # LABEL: LoadUncompressedSpriteData:
        # Stack operation: push de
        self.A = self.A & $F
        # 	ldh [hSpriteWidth], a ; each byte contains 8 pixels (in 1bpp), so tiles=bytes for width

        self.B = self.A
        self.A = 0x7
        self.A = (self.A - self.B) & 0xFF  #  7-w
        self.A = (self.A + 1) & 0xFF  #  8-w
        # 	srl a      ; (8-w)/2     ; horizontal center (in tiles, rounded up)

        self.B = self.A
        # 	add a

        # 	add a

        # 	add a

        self.A = (self.A - self.B) & 0xFF  #  7*((8-w)/2) ; skip for horizontal center (in tiles)
        # 	ldh [hSpriteOffset], a

        self.A = self.C
        # 	swap a

        self.A = self.A & $F
        self.B = self.A
        # 	add a

        # 	add a

        # 	add a     ; 8*tiles is height in bytes

        # 	ldh [hSpriteHeight], a

        self.A = 0x7
        self.A = (self.A - self.B) & 0xFF  #  7-h         ; skip for vertical center (in tiles, relative to current column)
        self.B = self.A
        # 	ldh a, [hSpriteOffset]

        # 	add b     ; 7*((8-w)/2) + 7-h ; combined overall offset (in tiles)

        # 	add a

        # 	add a

        # 	add a     ; 8*(7*((8-w)/2) + 7-h) ; combined overall offset (in bytes)

        # 	ldh [hSpriteOffset], a

        self.A = 0
        # 	ld [rRAMB], a

        self.HL = sSpriteBuffer0
        # self.ZeroSpriteBuffer()  #  zero buffer 0
        self.DE = sSpriteBuffer1
        self.HL = sSpriteBuffer0
        # self.AlignSpriteDataCentered()  #  copy and align buffer 1 to 0 (containing the MSB of the 2bpp sprite)
        self.HL = sSpriteBuffer1
        # self.ZeroSpriteBuffer()  #  zero buffer 1
        self.DE = sSpriteBuffer2
        self.HL = sSpriteBuffer1
        # self.AlignSpriteDataCentered()  #  copy and align buffer 2 to 1 (containing the LSB of the 2bpp sprite)
        # Stack operation: pop de
        # Jump to InterlaceMergeSpriteBuffers
        # 

        # ; copies and aligns the sprite data properly inside the sprite buffer

        # ; sprite buffers are 7*7 tiles in size, the loaded sprite is centered within this area

        # LABEL: AlignSpriteDataCentered:
        # 	ldh a, [hSpriteOffset]

        self.B = 0x0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        # 	ldh a, [hSpriteWidth]

        # .columnLoop

        # Stack operation: push af
        # Stack operation: push hl
        # 	ldh a, [hSpriteHeight]

        self.C = self.A
        # .columnInnerLoop

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .columnInnerLoop
        # Stack operation: pop hl
        self.BC = 7*8  #  7 tiles
        self.HL = (self.HL + BC) & 0xFF  #  advance one full column
        # Stack operation: pop af
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .columnLoop
        return
        # 

        # ; fills the sprite buffer (pointed to in hl) with zeros

        # LABEL: ZeroSpriteBuffer:
        self.BC = SPRITEBUFFERSIZE
        # .nextByteLoop

        self.A = 0
        # 	ld [hli], a

        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, .nextByteLoop
        return
        # 

        # ; combines the (7*7 tiles, 1bpp) sprite chunks in buffer 0 and 1 into a 2bpp sprite located in buffer 1 through 2

        # ; in the resulting sprite, the rows of the two source sprites are interlaced

        # ; de: output address

        # LABEL: InterlaceMergeSpriteBuffers:
        self.A = 0
        # 	ld [rRAMB], a

        # Stack operation: push de
        self.HL = sSpriteBuffer2 + (SPRITEBUFFERSIZE - 1)  #  destination: end of buffer 2
        self.DE = sSpriteBuffer1 + (SPRITEBUFFERSIZE - 1)  #  source 2: end of buffer 1
        self.BC = sSpriteBuffer0 + (SPRITEBUFFERSIZE - 1)  #  source 1: end of buffer 0
        self.A = SPRITEBUFFERSIZE/2  #  $c4
        # 	ldh [hSpriteInterlaceCounter], a

        # .interlaceLoop

        self.A = [de]
        self.DE = (self.DE - 1) & 0xFF
        # 	ld [hld], a   ; write byte of source 2

        self.A = [bc]
        self.BC = (self.BC - 1) & 0xFF
        # 	ld [hld], a   ; write byte of source 1

        self.A = [de]
        self.DE = (self.DE - 1) & 0xFF
        # 	ld [hld], a   ; write byte of source 2

        self.A = [bc]
        self.BC = (self.BC - 1) & 0xFF
        # 	ld [hld], a   ; write byte of source 1

        # 	ldh a, [hSpriteInterlaceCounter]

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hSpriteInterlaceCounter], a

        # Jump to nz, .interlaceLoop
        self.A = [wSpriteFlipped]
        self.A = self.A & self.A
        # Jump to z, .notFlipped
        self.BC = 2*SPRITEBUFFERSIZE
        self.HL = sSpriteBuffer1
        # .swapLoop

        # 	swap [hl]    ; if flipped swap nybbles in all bytes

        self.HL = (self.HL + 1) & 0xFF
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, .swapLoop
        # .notFlipped

        # Stack operation: pop hl
        self.DE = sSpriteBuffer1
        self.C = (2*SPRITEBUFFERSIZE)/16  #  $31, number of 16 byte chunks to be copied
        # 	ldh a, [hLoadedROMBank]

        self.B = self.A
        # Jump to CopyVideoData

