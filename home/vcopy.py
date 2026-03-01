class Z80_home_vcopy:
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
        # ; this function seems to be used only once

        # ; it store the address of a row and column of the VRAM background map in hl

        # ; INPUT: h - row, l - column, b - high byte of background tile map address in VRAM

        # LABEL: GetRowColAddressBgMap:
        self.A = 0
        # 	srl h

        # 	rr a

        # 	srl h

        # 	rr a

        # 	srl h

        # 	rr a

        self.A = self.A | self.L
        self.L = self.A
        self.A = self.B
        self.A = self.A | self.H
        self.H = self.A
        return
        # 

        # ; clears a VRAM background map with blank space tiles

        # ; INPUT: h - high byte of background tile map address in VRAM

        # LABEL: ClearBgMap:
        self.A = " "
        # Jump to .next
        self.A = self.L
        # .next

        self.DE = TILEMAP_AREA
        self.L = self.E
        # .loop

        # 	ld [hli], a

        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .loop
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # ; This function redraws a BG row of height 2 or a BG column of width 2.

        # ; One of its main uses is redrawing the row or column that will be exposed upon

        # ; scrolling the BG when the player takes a step. Redrawing only the exposed

        # ; row or column is more efficient than redrawing the entire screen.

        # ; However, this function is also called repeatedly to redraw the whole screen

        # ; when necessary. It is also used in trade animation and elevator code.

        # LABEL: RedrawRowOrColumn:
        # 	ldh a, [hRedrawRowOrColumnMode]

        self.A = self.A & self.A
        # 	ret z

        self.B = self.A
        self.A = 0
        # 	ldh [hRedrawRowOrColumnMode], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .redrawRow
        # .redrawColumn

        self.HL = wRedrawRowOrColumnSrcTiles
        # 	ldh a, [hRedrawRowOrColumnDest]

        self.E = self.A
        # 	ldh a, [hRedrawRowOrColumnDest + 1]

        self.D = self.A
        self.C = SCREEN_HEIGHT
        # .loop1

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        self.A = TILEMAP_WIDTH - 1
        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        # ; the following 4 lines wrap us from bottom to top if necessary

        self.A = self.D
        self.A = self.A & $3
        self.A = self.A | $98
        self.D = self.A
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop1
        self.A = 0
        # 	ldh [hRedrawRowOrColumnMode], a

        return
        # .redrawRow

        self.HL = wRedrawRowOrColumnSrcTiles
        # 	ldh a, [hRedrawRowOrColumnDest]

        self.E = self.A
        # 	ldh a, [hRedrawRowOrColumnDest + 1]

        self.D = self.A
        # Stack operation: push de
        # self..DrawHalf()  #  draw upper half
        # Stack operation: pop de
        self.A = 0xTILEMAP_WIDT  #  width of VRAM background map
        # 	add e

        self.E = self.A
        # 	; fall through and draw lower half

        # 

        # .DrawHalf

        self.C = SCREEN_WIDTH / 2
        # .loop2

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        self.A = self.E
        self.A = (self.A + 1) & 0xFF
        # ; the following 6 lines wrap us from the right edge to the left edge if necessary

        self.A = self.A & $1F
        self.B = self.A
        self.A = self.E
        self.A = self.A & $E0
        self.A = self.A | self.B
        self.E = self.A
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop2
        return
        # 

        # ; This function automatically transfers tile number data from the tile map at

        # ; wTileMap to VRAM during V-blank. Note that it only transfers one third of the

        # ; background per V-blank. It cycles through which third it draws.

        # ; This transfer is turned off when walking around the map, but is turned

        # ; on when talking to sprites, battling, using menus, etc. This is because

        # ; the above function, RedrawRowOrColumn, is used when walking to

        # ; improve efficiency.

        # LABEL: AutoBgMapTransfer:
        # 	ldh a, [hAutoBGTransferEnabled]

        self.A = self.A & self.A
        # 	ret z

        self.HL = sp + 0
        self.A = self.H
        # 	ldh [hSPTemp], a

        self.A = self.L
        # 	ldh [hSPTemp + 1], a ; save stack pointer

        # 	ldh a, [hAutoBGTransferPortion]

        self.A = self.A & self.A
        # Jump to z, .transferTopThird
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .transferMiddleThird
        # .transferBottomThird

        # 	hlcoord 0, 12

        self.SP = self.HL
        # 	ldh a, [hAutoBGTransferDest + 1]

        self.H = self.A
        # 	ldh a, [hAutoBGTransferDest]

        self.L = self.A
        self.DE = 0x12 * TILEMAP_WIDT
        self.HL = (self.HL + DE) & 0xFF
        self.A = 0  #  TRANSFERTOP
        # Jump to .doTransfer
        # .transferTopThird

        # 	hlcoord 0, 0

        self.SP = self.HL
        # 	ldh a, [hAutoBGTransferDest + 1]

        self.H = self.A
        # 	ldh a, [hAutoBGTransferDest]

        self.L = self.A
        self.A = TRANSFERMIDDLE
        # Jump to .doTransfer
        # .transferMiddleThird

        # 	hlcoord 0, 6

        self.SP = self.HL
        # 	ldh a, [hAutoBGTransferDest + 1]

        self.H = self.A
        # 	ldh a, [hAutoBGTransferDest]

        self.L = self.A
        self.DE = 0x6 * TILEMAP_WIDT
        self.HL = (self.HL + DE) & 0xFF
        self.A = TRANSFERBOTTOM
        # .doTransfer

        # 	ldh [hAutoBGTransferPortion], a ; store next portion

        self.B = 6
        # 

        # LABEL: TransferBgRows:
        # ; unrolled loop and using pop for speed

        # REPT SCREEN_WIDTH / 2 - 1

        # Stack operation: pop de
        # 	ld [hl], e

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], d

        self.L = (self.L + 1) & 0xFF
        # ENDR

        # Stack operation: pop de
        # 	ld [hl], e

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], d

        # 

        self.A = TILEMAP_WIDTH - (SCREEN_WIDTH - 1)
        # 	add l

        self.L = self.A
        # Jump to nc, .ok
        self.H = (self.H + 1) & 0xFF
        # .ok

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, TransferBgRows
        # 

        # 	ldh a, [hSPTemp]

        self.H = self.A
        # 	ldh a, [hSPTemp + 1]

        self.L = self.A
        self.SP = self.HL
        return
        # 

        # ; Copies [hVBlankCopyBGNumRows] rows from hVBlankCopyBGSource to hVBlankCopyBGDest.

        # ; If hVBlankCopyBGSource is XX00, the transfer is disabled.

        # LABEL: VBlankCopyBgMap:
        # 	ldh a, [hVBlankCopyBGSource] ; doubles as enabling byte

        self.A = self.A & self.A
        # 	ret z

        self.HL = sp + 0
        self.A = self.H
        # 	ldh [hSPTemp], a

        self.A = self.L
        # 	ldh [hSPTemp + 1], a ; save stack pointer

        # 	ldh a, [hVBlankCopyBGSource]

        self.L = self.A
        # 	ldh a, [hVBlankCopyBGSource + 1]

        self.H = self.A
        self.SP = self.HL
        # 	ldh a, [hVBlankCopyBGDest]

        self.L = self.A
        # 	ldh a, [hVBlankCopyBGDest + 1]

        self.H = self.A
        # 	ldh a, [hVBlankCopyBGNumRows]

        self.B = self.A
        self.A = 0
        # 	ldh [hVBlankCopyBGSource], a ; disable transfer so it doesn't continue next V-blank

        # Jump to TransferBgRows
        # 

        # 

        # LABEL: VBlankCopyDouble:
        # ; Copy [hVBlankCopyDoubleSize] 1bpp tiles

        # ; from hVBlankCopyDoubleSource to hVBlankCopyDoubleDest.

        # 

        # ; While we're here, convert to 2bpp.

        # ; The process is straightforward:

        # ; copy each byte twice.

        # 

        # 	ldh a, [hVBlankCopyDoubleSize]

        self.A = self.A & self.A
        # 	ret z

        # 

        self.HL = sp + 0
        self.A = self.H
        # 	ldh [hSPTemp], a

        self.A = self.L
        # 	ldh [hSPTemp + 1], a

        # 

        # 	ldh a, [hVBlankCopyDoubleSource]

        self.L = self.A
        # 	ldh a, [hVBlankCopyDoubleSource + 1]

        self.H = self.A
        self.SP = self.HL
        # 

        # 	ldh a, [hVBlankCopyDoubleDest]

        self.L = self.A
        # 	ldh a, [hVBlankCopyDoubleDest + 1]

        self.H = self.A
        # 

        # 	ldh a, [hVBlankCopyDoubleSize]

        self.B = self.A
        self.A = 0  #  transferred
        # 	ldh [hVBlankCopyDoubleSize], a

        # 

        # .loop

        # REPT TILE_SIZE / 4 - 1

        # Stack operation: pop de
        # 	ld [hl], e

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], e

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], d

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], d

        self.L = (self.L + 1) & 0xFF
        # ENDR

        # Stack operation: pop de
        # 	ld [hl], e

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], e

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], d

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], d

        self.HL = (self.HL + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # 

        self.A = self.L
        # 	ldh [hVBlankCopyDoubleDest], a

        self.A = self.H
        # 	ldh [hVBlankCopyDoubleDest + 1], a

        # 

        self.HL = sp + 0
        self.A = self.L
        # 	ldh [hVBlankCopyDoubleSource], a

        self.A = self.H
        # 	ldh [hVBlankCopyDoubleSource + 1], a

        # 

        # 	ldh a, [hSPTemp]

        self.H = self.A
        # 	ldh a, [hSPTemp + 1]

        self.L = self.A
        self.SP = self.HL
        # 

        return
        # 

        # 

        # LABEL: VBlankCopy:
        # ; Copy [hVBlankCopySize] 2bpp tiles (or 16 * [hVBlankCopySize] tile map entries)

        # ; from hVBlankCopySource to hVBlankCopyDest.

        # 

        # ; Source and destination addresses are updated,

        # ; so transfer can continue in subsequent calls.

        # 

        # 	ldh a, [hVBlankCopySize]

        self.A = self.A & self.A
        # 	ret z

        # 

        self.HL = sp + 0
        self.A = self.H
        # 	ldh [hSPTemp], a

        self.A = self.L
        # 	ldh [hSPTemp + 1], a

        # 

        # 	ldh a, [hVBlankCopySource]

        self.L = self.A
        # 	ldh a, [hVBlankCopySource + 1]

        self.H = self.A
        self.SP = self.HL
        # 

        # 	ldh a, [hVBlankCopyDest]

        self.L = self.A
        # 	ldh a, [hVBlankCopyDest + 1]

        self.H = self.A
        # 

        # 	ldh a, [hVBlankCopySize]

        self.B = self.A
        self.A = 0  #  transferred
        # 	ldh [hVBlankCopySize], a

        # 

        # .loop

        # REPT TILE_SIZE / 2 - 1

        # Stack operation: pop de
        # 	ld [hl], e

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], d

        self.L = (self.L + 1) & 0xFF
        # ENDR

        # Stack operation: pop de
        # 	ld [hl], e

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], d

        self.HL = (self.HL + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # 

        self.A = self.L
        # 	ldh [hVBlankCopyDest], a

        self.A = self.H
        # 	ldh [hVBlankCopyDest + 1], a

        # 

        self.HL = sp + 0
        self.A = self.L
        # 	ldh [hVBlankCopySource], a

        self.A = self.H
        # 	ldh [hVBlankCopySource + 1], a

        # 

        # 	ldh a, [hSPTemp]

        self.H = self.A
        # 	ldh a, [hSPTemp + 1]

        self.L = self.A
        self.SP = self.HL
        # 

        return
        # 

        # 

        # LABEL: UpdateMovingBgTiles:
        # ; Animate water and flower

        # ; tiles in the overworld.

        # 

        # 	ldh a, [hTileAnimations]

        self.A = self.A & self.A
        # 	ret z

        # 

        # 	ldh a, [hMovingBGTilesCounter1]

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hMovingBGTilesCounter1], a

        # Compare A with 20
        # 	ret c

        # Compare A with 21
        # Jump to z, .flower
        # 

        # ; water

        # 

        self.HL = vTileset tile $14
        self.C = 0x10
        # 

        self.A = [wMovingBGTilesCounter2]
        self.A = (self.A + 1) & 0xFF
        self.A = self.A & 7
        # 	ld [wMovingBGTilesCounter2], a

        # 

        self.A = self.A & 4
        # Jump to nz, .left
        # .right

        self.A = [hl]
        # 	rrca

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .right
        # Jump to .done
        # .left

        self.A = [hl]
        # 	rlca

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .left
        # .done

        # 	ldh a, [hTileAnimations]

        # 	rrca

        # 	ret nc

        # 

        self.A = 0
        # 	ldh [hMovingBGTilesCounter1], a

        return
        # 

        # .flower

        self.A = 0
        # 	ldh [hMovingBGTilesCounter1], a

        # 

        self.A = [wMovingBGTilesCounter2]
        self.A = self.A & 3
        # Compare A with 2
        self.HL = FlowerTile1
        # Jump to c, .copy
        self.HL = FlowerTile2
        # Jump to z, .copy
        self.HL = FlowerTile3
        # .copy

        self.DE = vTileset tile $03
        self.C = 0x10
        # .loop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # FlowerTile1: INCBIN "gfx/tilesets/flower/flower1.2bpp"

        # FlowerTile2: INCBIN "gfx/tilesets/flower/flower2.2bpp"

        # FlowerTile3: INCBIN "gfx/tilesets/flower/flower3.2bpp"


