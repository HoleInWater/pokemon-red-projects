class Z80_home_tilemap:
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
        # LABEL: FillMemory:
        # ; Fill bc bytes at hl with a.

        # Stack operation: push de
        self.D = self.A
        # .loop

        self.A = self.D
        # 	ld [hli], a

        self.BC = (self.BC - 1) & 0xFF
        self.A = self.B
        self.A = self.A | self.C
        # Jump to nz, .loop
        # Stack operation: pop de
        return
        # 

        # LABEL: UncompressSpriteFromDE:
        # ; Decompress pic at a:de.

        self.HL = wSpriteInputPtr
        # 	ld [hl], e

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], d

        # Jump to UncompressSpriteData
        # 

        # LABEL: SaveScreenTilesToBuffer2:
        # 	hlcoord 0, 0

        self.DE = wTileMapBackup2
        self.BC = SCREEN_AREA
        # self.CopyData()
        return
        # 

        # LABEL: LoadScreenTilesFromBuffer2:
        # self.LoadScreenTilesFromBuffer2DisableBGTransfer()
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # ; loads screen tiles stored in wTileMapBackup2 but leaves hAutoBGTransferEnabled disabled

        # LABEL: LoadScreenTilesFromBuffer2DisableBGTransfer:
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        self.HL = wTileMapBackup2
        # 	decoord 0, 0

        self.BC = SCREEN_AREA
        # self.CopyData()
        return
        # 

        # LABEL: SaveScreenTilesToBuffer1:
        # 	hlcoord 0, 0

        self.DE = wTileMapBackup
        self.BC = SCREEN_AREA
        # Jump to CopyData
        # 

        # LABEL: LoadScreenTilesFromBuffer1:
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        self.HL = wTileMapBackup
        # 	decoord 0, 0

        self.BC = SCREEN_AREA
        # self.CopyData()
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        return

