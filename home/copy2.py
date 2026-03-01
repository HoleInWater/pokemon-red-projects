class Z80_home_copy2:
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
        # LABEL: FarCopyData2:
        # ; Identical to FarCopyData, but uses hROMBankTemp

        # ; as temp space instead of wBuffer.

        # 	ldh [hROMBankTemp], a

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        # 	ldh a, [hROMBankTemp]

        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.CopyData()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # LABEL: FarCopyData3:
        # ; Copy bc bytes from a:de to hl.

        # 	ldh [hROMBankTemp], a

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        # 	ldh a, [hROMBankTemp]

        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push de
        self.D = self.H
        self.E = self.L
        # Stack operation: pop hl
        # self.CopyData()
        # Stack operation: pop de
        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # LABEL: FarCopyDataDouble:
        # ; Expand bc bytes of 1bpp image data

        # ; from a:hl to 2bpp data at de.

        # 	ldh [hROMBankTemp], a

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        # 	ldh a, [hROMBankTemp]

        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # .loop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.C
        self.A = self.A | self.B
        # Jump to nz, .loop
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # LABEL: CopyVideoData:
        # ; Wait for the next VBlank, then copy c 2bpp

        # ; tiles from b:de to hl, 8 tiles at a time.

        # ; This takes c/8 frames.

        # 

        # 	ldh a, [hAutoBGTransferEnabled]

        # Stack operation: push af
        self.A = 0  #  disable auto-transfer while copying
        # 	ldh [hAutoBGTransferEnabled], a

        # 

        # 	ldh a, [hLoadedROMBank]

        # 	ldh [hROMBankTemp], a

        # 

        self.A = self.B
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # 

        self.A = self.E
        # 	ldh [hVBlankCopySource], a

        self.A = self.D
        # 	ldh [hVBlankCopySource + 1], a

        # 

        self.A = self.L
        # 	ldh [hVBlankCopyDest], a

        self.A = self.H
        # 	ldh [hVBlankCopyDest + 1], a

        # 

        # .loop

        self.A = self.C
        # Compare A with 8
        # Jump to nc, .keepgoing
        # 

        # .done

        # 	ldh [hVBlankCopySize], a

        # self.DelayFrame()
        # 	ldh a, [hROMBankTemp]

        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Stack operation: pop af
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # .keepgoing

        self.A = 8
        # 	ldh [hVBlankCopySize], a

        # self.DelayFrame()
        self.A = self.C
        self.A = (self.A - 8) & 0xFF
        self.C = self.A
        # Jump to .loop
        # 

        # LABEL: CopyVideoDataDouble:
        # ; Wait for the next VBlank, then copy c 1bpp

        # ; tiles from b:de to hl, 8 tiles at a time.

        # ; This takes c/8 frames.

        # 	ldh a, [hAutoBGTransferEnabled]

        # Stack operation: push af
        self.A = 0  #  disable auto-transfer while copying
        # 	ldh [hAutoBGTransferEnabled], a

        # 	ldh a, [hLoadedROMBank]

        # 	ldh [hROMBankTemp], a

        # 

        self.A = self.B
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # 

        self.A = self.E
        # 	ldh [hVBlankCopyDoubleSource], a

        self.A = self.D
        # 	ldh [hVBlankCopyDoubleSource + 1], a

        # 

        self.A = self.L
        # 	ldh [hVBlankCopyDoubleDest], a

        self.A = self.H
        # 	ldh [hVBlankCopyDoubleDest + 1], a

        # 

        # .loop

        self.A = self.C
        # Compare A with 8
        # Jump to nc, .keepgoing
        # 

        # .done

        # 	ldh [hVBlankCopyDoubleSize], a

        # self.DelayFrame()
        # 	ldh a, [hROMBankTemp]

        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Stack operation: pop af
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # .keepgoing

        self.A = 8
        # 	ldh [hVBlankCopyDoubleSize], a

        # self.DelayFrame()
        self.A = self.C
        self.A = (self.A - 8) & 0xFF
        self.C = self.A
        # Jump to .loop
        # 

        # LABEL: ClearScreenArea:
        # ; Clear tilemap area cxb at hl.

        self.A = " "
        self.DE = 0xSCREEN_WIDT
        # .loopRows

        # Stack operation: push hl
        # Stack operation: push bc
        # .loopTiles

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loopTiles
        # Stack operation: pop bc
        # Stack operation: pop hl
        self.HL = (self.HL + DE) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loopRows
        return
        # 

        # LABEL: CopyScreenTileBufferToVRAM:
        # ; Copy wTileMap to the BG Map starting at b * $100.

        # ; This is done in thirds of 6 rows, so it takes 3 frames.

        # 

        self.C = SCREEN_HEIGHT / 3
        # 

        # 	lb hl, 0, 0

        # 	decoord 0, 6 * 0

        # self..setup()
        # self.DelayFrame()
        # 

        # 	lb hl, SCREEN_HEIGHT / 3, 0

        # 	decoord 0, 6 * 1

        # self..setup()
        # self.DelayFrame()
        # 

        # 	lb hl, 2 * SCREEN_HEIGHT / 3, 0

        # 	decoord 0, 6 * 2

        # self..setup()
        # Jump to DelayFrame
        # 

        # .setup

        self.A = self.D
        # 	ldh [hVBlankCopyBGSource+1], a

        # self.GetRowColAddressBgMap()
        self.A = self.L
        # 	ldh [hVBlankCopyBGDest], a

        self.A = self.H
        # 	ldh [hVBlankCopyBGDest+1], a

        self.A = self.C
        # 	ldh [hVBlankCopyBGNumRows], a

        self.A = self.E
        # 	ldh [hVBlankCopyBGSource], a

        return
        # 

        # LABEL: ClearScreen:
        # ; Clear wTileMap, then wait

        # ; for the bg map to update.

        self.BC = SCREEN_AREA
        self.B = (self.B + 1) & 0xFF
        # 	hlcoord 0, 0

        self.A = " "
        # .loop

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # Jump to Delay3

