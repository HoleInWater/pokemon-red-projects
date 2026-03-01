class Z80_home_uncompress:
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
        # ; wSpriteLoadFlags bits, streamed from compressed sprite data

        # 	const_def

        # 	const BIT_USE_SPRITE_BUFFER_2 ; 0

        # 	const BIT_LAST_SPRITE_CHUNK   ; 1

        # 

        # ; bankswitches and runs _UncompressSpriteData

        # ; bank is given in a, sprite input stream is pointed to in wSpriteInputPtr

        # LABEL: UncompressSpriteData:
        self.B = self.A
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = self.B
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.A = RAMG_SRAM_ENABLE
        # 	ld [rRAMG], a

        self.A = 0
        # 	ld [rRAMB], a

        # self._UncompressSpriteData()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # ; initializes necessary data to load a sprite and runs UncompressSpriteDataLoop

        # LABEL: _UncompressSpriteData:
        self.HL = sSpriteBuffer1
        self.C = LOW(2 * SPRITEBUFFERSIZE)
        self.B = HIGH(2 * SPRITEBUFFERSIZE)
        self.A = 0
        # self.FillMemory()  #  clear sprite buffer 1 and 2
        self.A = 0x1
        # 	ld [wSpriteInputBitCounter], a

        self.A = 0x3
        # 	ld [wSpriteOutputBitOffset], a

        self.A = 0
        # 	ld [wSpriteCurPosX], a

        # 	ld [wSpriteCurPosY], a

        # 	ld [wSpriteLoadFlags], a

        # self.ReadNextInputByte()  #  first byte of input determines sprite width (high nybble) and height (low nybble) in tiles (8x8 pixels)
        self.B = self.A
        self.A = self.A & $F
        # 	add a

        # 	add a

        # 	add a

        # 	ld [wSpriteHeight], a

        self.A = self.B
        # 	swap a

        self.A = self.A & $F
        # 	add a

        # 	add a

        # 	add a

        # 	ld [wSpriteWidth], a

        # self.ReadNextInputBit()
        # 	ld [wSpriteLoadFlags], a ; initialize bit1 to 0 and bit0 to the first input bit

        #                              ; this will load two chunks of data to sSpriteBuffer1 and sSpriteBuffer2

        #                              ; bit 0 decides in which one the first chunk is placed

        # 	; fall through

        # 

        # ; uncompresses a chunk from the sprite input data stream (pointed to by wSpriteInputPtr) into sSpriteBuffer1 or sSpriteBuffer2

        # ; each chunk is a 1bpp sprite. A 2bpp sprite consist of two chunks which are merged afterwards

        # ; note that this is an endless loop which is terminated during a call to MoveToNextBufferPosition by manipulating the stack

        # LABEL: UncompressSpriteDataLoop:
        self.HL = sSpriteBuffer1
        self.A = [wSpriteLoadFlags]
        # 	bit BIT_USE_SPRITE_BUFFER_2, a

        # Jump to z, .useSpriteBuffer1  #  check which buffer to use
        self.HL = sSpriteBuffer2
        # .useSpriteBuffer1

        # self.StoreSpriteOutputPointer()
        self.A = [wSpriteLoadFlags]
        # 	bit BIT_LAST_SPRITE_CHUNK, a

        # Jump to z, .startDecompression  #  check if last iteration
        # self.ReadNextInputBit()  #  if last chunk, read 1-2 bit unpacking mode
        self.A = self.A & self.A
        # Jump to z, .unpackingMode0  #  0   -> mode 0
        # self.ReadNextInputBit()  #  1 0 -> mode 1
        self.A = (self.A + 1) & 0xFF  #  1 1 -> mode 2
        # .unpackingMode0

        # 	ld [wSpriteUnpackMode], a

        # .startDecompression

        # self.ReadNextInputBit()
        self.A = self.A & self.A
        # Jump to z, .readRLEncodedZeros  #  if first bit is 0, the input starts with zeroes, otherwise with (non-zero) input
        # .readNextInput

        # self.ReadNextInputBit()
        self.C = self.A
        # self.ReadNextInputBit()
        # 	sla c

        self.A = self.A | self.C  #  read next two bits into c
        self.A = self.A & self.A
        # Jump to z, .readRLEncodedZeros  #  00 -> RLEncoded zeroes following
        # self.WriteSpriteBitsToBuffer()  #  otherwise write input to output and repeat
        # self.MoveToNextBufferPosition()
        # Jump to .readNextInput
        # .readRLEncodedZeros

        self.C = 0x0  #  number of zeroes it length encoded, the number
        # .countConsecutiveOnesLoop      ; of consecutive ones determines the number of bits the number has

        # self.ReadNextInputBit()
        self.A = self.A & self.A
        # Jump to z, .countConsecutiveOnesFinished
        self.C = (self.C + 1) & 0xFF
        # Jump to .countConsecutiveOnesLoop
        # .countConsecutiveOnesFinished

        self.A = self.C
        # 	add a

        self.HL = LengthEncodingOffsetList
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.A = [hli]  #  read offset that is added to the number later on
        self.E = self.A  #  adding an offset of 2^length - 1 makes every integer uniquely
        self.D = [hl]  #  representable in the length encoding and saves bits
        # Stack operation: push de
        self.C = (self.C + 1) & 0xFF
        self.E = 0x0
        self.D = self.E
        # .readNumberOfZerosLoop        ; reads the next c+1 bits of input

        # self.ReadNextInputBit()
        self.A = self.A | self.E
        self.E = self.A
        self.C = (self.C - 1) & 0xFF
        # Jump to z, .readNumberOfZerosDone
        # 	sla e

        # 	rl d

        # Jump to .readNumberOfZerosLoop
        # .readNumberOfZerosDone

        # Stack operation: pop hl  #  add the offset
        self.HL = (self.HL + DE) & 0xFF
        self.E = self.L
        self.D = self.H
        # .writeZerosLoop

        self.B = self.E
        self.A = 0  #  write 00 to buffer
        # self.WriteSpriteBitsToBuffer()
        self.E = self.B
        # self.MoveToNextBufferPosition()
        self.DE = (self.DE - 1) & 0xFF
        self.A = self.D
        self.A = self.A & self.A
        # Jump to nz, .continueLoop
        self.A = self.E
        self.A = self.A & self.A
        # .continueLoop

        # Jump to nz, .writeZerosLoop
        # Jump to .readNextInput
        # 

        # ; moves output pointer to next position

        # ; also cancels the calling function if the all output is done (by removing the return pointer from stack)

        # ; and calls postprocessing functions according to the unpack mode

        # LABEL: MoveToNextBufferPosition:
        self.A = [wSpriteHeight]
        self.B = self.A
        self.A = [wSpriteCurPosY]
        self.A = (self.A + 1) & 0xFF
        # Compare A with b
        # Jump to z, .curColumnDone
        # 	ld [wSpriteCurPosY], a

        self.A = [wSpriteOutputPtr]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wSpriteOutputPtr], a

        # 	ret nz

        self.A = [wSpriteOutputPtr+1]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wSpriteOutputPtr+1], a

        return
        # .curColumnDone

        self.A = 0
        # 	ld [wSpriteCurPosY], a

        self.A = [wSpriteOutputBitOffset]
        self.A = self.A & self.A
        # Jump to z, .bitOffsetsDone
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSpriteOutputBitOffset], a

        self.HL = wSpriteOutputPtrCached
        self.A = [hli]
        # 	ld [wSpriteOutputPtr], a

        self.A = [hl]
        # 	ld [wSpriteOutputPtr+1], a

        return
        # .bitOffsetsDone

        self.A = 0x3
        # 	ld [wSpriteOutputBitOffset], a

        self.A = [wSpriteCurPosX]
        # 	add $8

        # 	ld [wSpriteCurPosX], a

        self.B = self.A
        self.A = [wSpriteWidth]
        # Compare A with b
        # Jump to z, .allColumnsDone
        self.A = [wSpriteOutputPtr]
        self.L = self.A
        self.A = [wSpriteOutputPtr+1]
        self.H = self.A
        self.HL = (self.HL + 1) & 0xFF
        # Jump to StoreSpriteOutputPointer
        # .allColumnsDone

        # Stack operation: pop hl
        self.A = 0
        # 	ld [wSpriteCurPosX], a

        self.A = [wSpriteLoadFlags]
        # 	bit BIT_LAST_SPRITE_CHUNK, a

        # Jump to nz, .done  #  test if there is one more sprite to go
        # 	xor 1 << BIT_USE_SPRITE_BUFFER_2

        # 	set BIT_LAST_SPRITE_CHUNK, a

        # 	ld [wSpriteLoadFlags], a

        # Jump to UncompressSpriteDataLoop
        # .done

        # Jump to UnpackSprite
        # 

        # ; writes 2 bits (from a) to the output buffer (pointed to from wSpriteOutputPtr)

        # LABEL: WriteSpriteBitsToBuffer:
        self.E = self.A
        self.A = [wSpriteOutputBitOffset]
        self.A = self.A & self.A
        # Jump to z, .offset0
        # Compare A with $2
        # Jump to c, .offset1
        # Jump to z, .offset2
        # 	rrc e ; offset 3

        # 	rrc e

        # Jump to .offset0
        # .offset1

        # 	sla e

        # 	sla e

        # Jump to .offset0
        # .offset2

        # 	swap e

        # .offset0

        self.A = [wSpriteOutputPtr]
        self.L = self.A
        self.A = [wSpriteOutputPtr+1]
        self.H = self.A
        self.A = [hl]
        self.A = self.A | self.E
        # 	ld [hl], a

        return
        # 

        # ; reads next bit from input stream and returns it in a

        # LABEL: ReadNextInputBit:
        self.A = [wSpriteInputBitCounter]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .curByteHasMoreBitsToRead
        # self.ReadNextInputByte()
        # 	ld [wSpriteInputCurByte], a

        self.A = 0x8
        # .curByteHasMoreBitsToRead

        # 	ld [wSpriteInputBitCounter], a

        self.A = [wSpriteInputCurByte]
        # 	rlca

        # 	ld [wSpriteInputCurByte], a

        self.A = self.A & $1
        return
        # 

        # ; reads next byte from input stream and returns it in a

        # LABEL: ReadNextInputByte:
        self.A = [wSpriteInputPtr]
        self.L = self.A
        self.A = [wSpriteInputPtr+1]
        self.H = self.A
        self.A = [hli]
        self.B = self.A
        self.A = self.L
        # 	ld [wSpriteInputPtr], a

        self.A = self.H
        # 	ld [wSpriteInputPtr+1], a

        self.A = self.B
        return
        # 

        # ; the nth item is 2^n - 1

        # LABEL: LengthEncodingOffsetList:
        # 	dw %0000000000000001

        # 	dw %0000000000000011

        # 	dw %0000000000000111

        # 	dw %0000000000001111

        # 	dw %0000000000011111

        # 	dw %0000000000111111

        # 	dw %0000000001111111

        # 	dw %0000000011111111

        # 	dw %0000000111111111

        # 	dw %0000001111111111

        # 	dw %0000011111111111

        # 	dw %0000111111111111

        # 	dw %0001111111111111

        # 	dw %0011111111111111

        # 	dw %0111111111111111

        # 	dw %1111111111111111

        # 

        # ; unpacks the sprite data depending on the unpack mode

        # LABEL: UnpackSprite:
        self.A = [wSpriteUnpackMode]
        # Compare A with $2
        # Jump to z, UnpackSpriteMode2
        self.A = self.A & self.A
        # Jump to nz, XorSpriteChunks
        self.HL = sSpriteBuffer1
        # self.SpriteDifferentialDecode()
        self.HL = sSpriteBuffer2
        # 	; fall through

        # 

        # ; decodes differential encoded sprite data

        # ; input bit value 0 preserves the current bit value and input bit value 1 toggles it (starting from initial value 0).

        # LABEL: SpriteDifferentialDecode:
        self.A = 0
        # 	ld [wSpriteCurPosX], a

        # 	ld [wSpriteCurPosY], a

        # self.StoreSpriteOutputPointer()
        self.A = [wSpriteFlipped]
        self.A = self.A & self.A
        # Jump to z, .notFlipped
        self.HL = DecodeNybble0TableFlipped
        self.DE = DecodeNybble1TableFlipped
        # Jump to .storeDecodeTablesPointers
        # .notFlipped

        self.HL = DecodeNybble0Table
        self.DE = DecodeNybble1Table
        # .storeDecodeTablesPointers

        self.A = self.L
        # 	ld [wSpriteDecodeTable0Ptr], a

        self.A = self.H
        # 	ld [wSpriteDecodeTable0Ptr+1], a

        self.A = self.E
        # 	ld [wSpriteDecodeTable1Ptr], a

        self.A = self.D
        # 	ld [wSpriteDecodeTable1Ptr+1], a

        self.E = 0x0  #  last decoded nybble, initialized to 0
        # .decodeNextByteLoop

        self.A = [wSpriteOutputPtr]
        self.L = self.A
        self.A = [wSpriteOutputPtr+1]
        self.H = self.A
        self.A = [hl]
        self.B = self.A
        # 	swap a

        self.A = self.A & $F
        # self.DifferentialDecodeNybble()  #  decode high nybble
        # 	swap a

        self.D = self.A
        self.A = self.B
        self.A = self.A & $F
        # self.DifferentialDecodeNybble()  #  decode low nybble
        self.A = self.A | self.D
        self.B = self.A
        self.A = [wSpriteOutputPtr]
        self.L = self.A
        self.A = [wSpriteOutputPtr+1]
        self.H = self.A
        self.A = self.B
        # 	ld [hl], a                        ; write back decoded data

        self.A = [wSpriteHeight]
        # 	add l                             ; move on to next column

        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        # 	ld [wSpriteOutputPtr], a

        self.A = self.H
        # 	ld [wSpriteOutputPtr+1], a

        self.A = [wSpriteCurPosX]
        # 	add $8

        # 	ld [wSpriteCurPosX], a

        self.B = self.A
        self.A = [wSpriteWidth]
        # Compare A with b
        # Jump to nz, .decodeNextByteLoop  #  test if current row is done
        self.A = 0
        self.E = self.A
        # 	ld [wSpriteCurPosX], a

        self.A = [wSpriteCurPosY]  #  move on to next row
        self.A = (self.A + 1) & 0xFF
        # 	ld [wSpriteCurPosY], a

        self.B = self.A
        self.A = [wSpriteHeight]
        # Compare A with b
        # Jump to z, .done  #  test if all rows finished
        self.A = [wSpriteOutputPtrCached]
        self.L = self.A
        self.A = [wSpriteOutputPtrCached+1]
        self.H = self.A
        self.HL = (self.HL + 1) & 0xFF
        # self.StoreSpriteOutputPointer()
        # Jump to .decodeNextByteLoop
        # .done

        self.A = 0
        # 	ld [wSpriteCurPosY], a

        return
        # 

        # ; decodes the nybble stored in a. Last decoded data is assumed to be in e (needed to determine if initial value is 0 or 1)

        # LABEL: DifferentialDecodeNybble:
        # 	srl a               ; c=a%2, a/=2

        self.C = 0x0
        # Jump to nc, .evenNumber
        self.C = 0x1
        # .evenNumber

        self.L = self.A
        self.A = [wSpriteFlipped]
        self.A = self.A & self.A
        # Jump to z, .notFlipped  #  determine if initial value is 0 or one
        # 	bit 3, e              ; if flipped, consider MSB of last data

        # Jump to .selectLookupTable
        # .notFlipped

        # 	bit 0, e              ; else consider LSB

        # .selectLookupTable

        self.E = self.L
        # Jump to nz, .initialValue1  #  load the appropriate table
        self.A = [wSpriteDecodeTable0Ptr]
        self.L = self.A
        self.A = [wSpriteDecodeTable0Ptr+1]
        # Jump to .tableLookup
        # .initialValue1

        self.A = [wSpriteDecodeTable1Ptr]
        self.L = self.A
        self.A = [wSpriteDecodeTable1Ptr+1]
        # .tableLookup

        self.H = self.A
        self.A = self.E
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.A = [hl]
        # 	bit 0, c

        # Jump to nz, .selectLowNybble
        # 	swap a  ; select high nybble

        # .selectLowNybble

        self.A = self.A & $F
        self.E = self.A  #  update last decoded data
        return
        # 

        # LABEL: DecodeNybble0Table:
        # 	dn $0, $1

        # 	dn $3, $2

        # 	dn $7, $6

        # 	dn $4, $5

        # 	dn $f, $e

        # 	dn $c, $d

        # 	dn $8, $9

        # 	dn $b, $a

        # LABEL: DecodeNybble1Table:
        # 	dn $f, $e

        # 	dn $c, $d

        # 	dn $8, $9

        # 	dn $b, $a

        # 	dn $0, $1

        # 	dn $3, $2

        # 	dn $7, $6

        # 	dn $4, $5

        # LABEL: DecodeNybble0TableFlipped:
        # 	dn $0, $8

        # 	dn $c, $4

        # 	dn $e, $6

        # 	dn $2, $a

        # 	dn $f, $7

        # 	dn $3, $b

        # 	dn $1, $9

        # 	dn $d, $5

        # LABEL: DecodeNybble1TableFlipped:
        # 	dn $f, $7

        # 	dn $3, $b

        # 	dn $1, $9

        # 	dn $d, $5

        # 	dn $0, $8

        # 	dn $c, $4

        # 	dn $e, $6

        # 	dn $2, $a

        # 

        # ; combines the two loaded chunks with xor (the chunk loaded second is the destination). The source chunk is differential decoded beforehand.

        # LABEL: XorSpriteChunks:
        self.A = 0
        # 	ld [wSpriteCurPosX], a

        # 	ld [wSpriteCurPosY], a

        # self.ResetSpriteBufferPointers()
        self.A = [wSpriteOutputPtr]  #  points to buffer 1 or 2, depending on flags
        self.L = self.A
        self.A = [wSpriteOutputPtr+1]
        self.H = self.A
        # self.SpriteDifferentialDecode()  #  decode buffer 1 or 2, depending on flags
        # self.ResetSpriteBufferPointers()
        self.A = [wSpriteOutputPtr]  #  source buffer, points to buffer 1 or 2, depending on flags
        self.L = self.A
        self.A = [wSpriteOutputPtr+1]
        self.H = self.A
        self.A = [wSpriteOutputPtrCached]  #  destination buffer, points to buffer 2 or 1, depending on flags
        self.E = self.A
        self.A = [wSpriteOutputPtrCached+1]
        self.D = self.A
        # .xorChunksLoop

        self.A = [wSpriteFlipped]
        self.A = self.A & self.A
        # Jump to z, .notFlipped
        # Stack operation: push de
        self.A = [de]
        self.B = self.A
        # 	swap a

        self.A = self.A & $F
        # self.ReverseNybble()  #  if flipped reverse the nybbles in the destination buffer
        # 	swap a

        self.C = self.A
        self.A = self.B
        self.A = self.A & $F
        # self.ReverseNybble()
        self.A = self.A | self.C
        # Stack operation: pop de
        # 	ld [de], a

        # .notFlipped

        self.A = [hli]
        self.B = self.A
        self.A = [de]
        # 	xor b

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [wSpriteCurPosY]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wSpriteCurPosY], a             ; go to next row

        self.B = self.A
        self.A = [wSpriteHeight]
        # Compare A with b
        # Jump to nz, .xorChunksLoop  #  test if column finished
        self.A = 0
        # 	ld [wSpriteCurPosY], a

        self.A = [wSpriteCurPosX]
        # 	add $8

        # 	ld [wSpriteCurPosX], a             ; go to next column

        self.B = self.A
        self.A = [wSpriteWidth]
        # Compare A with b
        # Jump to nz, .xorChunksLoop  #  test if all columns finished
        self.A = 0
        # 	ld [wSpriteCurPosX], a

        return
        # 

        # ; reverses the bits in the nybble given in register a

        # LABEL: ReverseNybble:
        self.DE = NybbleReverseTable
        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        self.A = [de]
        return
        # 

        # ; resets sprite buffer pointers to buffer 1 and 2, depending on wSpriteLoadFlags

        # LABEL: ResetSpriteBufferPointers:
        self.A = [wSpriteLoadFlags]
        # 	bit BIT_USE_SPRITE_BUFFER_2, a

        # Jump to nz, .buffer2Selected
        self.DE = sSpriteBuffer1
        self.HL = sSpriteBuffer2
        # Jump to .storeBufferPointers
        # .buffer2Selected

        self.DE = sSpriteBuffer2
        self.HL = sSpriteBuffer1
        # .storeBufferPointers

        self.A = self.L
        # 	ld [wSpriteOutputPtr], a

        self.A = self.H
        # 	ld [wSpriteOutputPtr+1], a

        self.A = self.E
        # 	ld [wSpriteOutputPtrCached], a

        self.A = self.D
        # 	ld [wSpriteOutputPtrCached+1], a

        return
        # 

        # ; maps each nybble to its reverse

        # LABEL: NybbleReverseTable:
        # 	db $0, $8, $4, $c, $2, $a, $6, $e, $1, $9, $5, $d, $3, $b, $7, $f

        # 

        # ; combines the two loaded chunks with xor (the chunk loaded second is the destination). Both chunks are differential decoded beforehand.

        # LABEL: UnpackSpriteMode2:
        # self.ResetSpriteBufferPointers()
        self.A = [wSpriteFlipped]
        # Stack operation: push af
        self.A = 0
        # 	ld [wSpriteFlipped], a            ; temporarily clear flipped flag for decoding the destination chunk

        self.A = [wSpriteOutputPtrCached]
        self.L = self.A
        self.A = [wSpriteOutputPtrCached+1]
        self.H = self.A
        # self.SpriteDifferentialDecode()
        # self.ResetSpriteBufferPointers()
        # Stack operation: pop af
        # 	ld [wSpriteFlipped], a

        # Jump to XorSpriteChunks
        # 

        # ; stores hl into the output pointers

        # LABEL: StoreSpriteOutputPointer:
        self.A = self.L
        # 	ld [wSpriteOutputPtr], a

        # 	ld [wSpriteOutputPtrCached], a

        self.A = self.H
        # 	ld [wSpriteOutputPtr+1], a

        # 	ld [wSpriteOutputPtrCached+1], a

        return

