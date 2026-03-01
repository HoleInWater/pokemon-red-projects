class Z80_engine_overworld_update_map:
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
        # ; replaces a tile block with the one specified in [wNewTileBlockID]

        # ; and redraws the map view if necessary

        # ; b = Y

        # ; c = X

        # LABEL: ReplaceTileBlock
        # self.GetPredefRegisters()
        self.HL = wOverworldMap
        self.A = [wCurMapWidth]
        # 	add $6

        self.E = self.A
        self.D = 0x0
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.E = 0x3
        self.HL = (self.HL + DE) & 0xFF
        self.E = self.A
        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, .addX
        # ; add width * Y

        # .addWidthYTimesLoop

        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .addWidthYTimesLoop
        # .addX

        self.HL = (self.HL + BC) & 0xFF  #  add X
        self.A = [wNewTileBlockID]
        # 	ld [hl], a

        self.A = [wCurrentTileBlockMapViewPointer]
        self.C = self.A
        self.A = [wCurrentTileBlockMapViewPointer + 1]
        self.B = self.A
        # self.CompareHLWithBC()
        # 	ret c ; return if the replaced tile block is below the map view in memory

        # Stack operation: push hl
        self.L = self.E
        self.H = 0x0
        self.E = 0x6
        self.D = self.H
        self.HL = (self.HL + HL) & 0xFF
        self.HL = (self.HL + HL) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        # self.CompareHLWithBC()
        # 	ret c ; return if the replaced tile block is above the map view in memory

        # 

        # LABEL: RedrawMapView
        self.A = [wIsInBattle]
        self.A = (self.A + 1) & 0xFF
        # 	ret z

        # 	ldh a, [hAutoBGTransferEnabled]

        # Stack operation: push af
        # 	ldh a, [hTileAnimations]

        # Stack operation: push af
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	ldh [hTileAnimations], a

        # self.LoadCurrentMapView()
        # self.RunDefaultPaletteCommand()
        self.HL = wMapViewVRAMPointer
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = 0x-2 * TILEMAP_WIDT
        self.HL = (self.HL + DE) & 0xFF
        self.A = self.H
        self.A = self.A & $3
        self.A = self.A | $98
        self.A = self.L
        # 	ld [wBuffer], a

        self.A = self.H
        # 	ld [wBuffer + 1], a ; this copy of the address is not used

        self.A = 2
        # 	ldh [hRedrawMapViewRowOffset], a

        self.C = SCREEN_HEIGHT / 2  #  number of rows of 2x2 tiles (this covers the whole screen)
        # .redrawRowLoop

        # Stack operation: push bc
        # Stack operation: push hl
        # Stack operation: push hl
        self.HL = 0xwTileMap - 2 * SCREEN_WIDT
        self.DE = 0xSCREEN_WIDT
        # 	ldh a, [hRedrawMapViewRowOffset]

        # .calcWRAMAddrLoop

        self.HL = (self.HL + DE) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .calcWRAMAddrLoop
        # self.CopyToRedrawRowOrColumnSrcTiles()
        # Stack operation: pop hl
        self.DE = 0xTILEMAP_WIDT
        # 	ldh a, [hRedrawMapViewRowOffset]

        self.C = self.A
        # .calcVRAMAddrLoop

        self.HL = (self.HL + DE) & 0xFF
        self.A = self.H
        self.A = self.A & $3
        self.A = self.A | $98
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .calcVRAMAddrLoop
        # 	ldh [hRedrawRowOrColumnDest + 1], a

        self.A = self.L
        # 	ldh [hRedrawRowOrColumnDest], a

        self.A = REDRAW_ROW
        # 	ldh [hRedrawRowOrColumnMode], a

        # self.DelayFrame()
        self.HL = hRedrawMapViewRowOffset
        # 	inc [hl]

        # 	inc [hl]

        # Stack operation: pop hl
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .redrawRowLoop
        # Stack operation: pop af
        # 	ldh [hTileAnimations], a

        # Stack operation: pop af
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # LABEL: CompareHLWithBC
        self.A = self.H
        self.A = (self.A - self.B) & 0xFF
        # 	ret nz

        self.A = self.L
        self.A = (self.A - self.C) & 0xFF
        return

