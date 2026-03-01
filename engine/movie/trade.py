class Z80_engine_movie_trade:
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
        # LABEL: InternalClockTradeAnim
        # ; Do the trading animation with the player's gameboy on the left.

        # ; In-game trades and internally clocked link cable trades use this.

        self.A = [wTradedPlayerMonSpecies]
        # 	ld [wLeftGBMonSpecies], a

        self.A = [wTradedEnemyMonSpecies]
        # 	ld [wRightGBMonSpecies], a

        self.DE = InternalClockTradeFuncSequence
        # Jump to TradeAnimCommon
        # 

        # LABEL: ExternalClockTradeAnim
        # ; Do the trading animation with the player's gameboy on the right.

        # ; Externally clocked link cable trades use this.

        self.A = [wTradedEnemyMonSpecies]
        # 	ld [wLeftGBMonSpecies], a

        self.A = [wTradedPlayerMonSpecies]
        # 	ld [wRightGBMonSpecies], a

        self.DE = ExternalClockTradeFuncSequence
        # 

        # LABEL: TradeAnimCommon
        self.A = [wOptions]
        # Stack operation: push af
        # 	ldh a, [hSCY]

        # Stack operation: push af
        # 	ldh a, [hSCX]

        # Stack operation: push af
        self.A = 0
        # 	ld [wOptions], a

        # 	ldh [hSCY], a

        # 	ldh [hSCX], a

        # Stack operation: push de
        # .loop

        # Stack operation: pop de
        self.A = [de]
        # Compare A with $ff
        # Jump to z, .done
        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: push de
        self.HL = TradeFuncPointerTable
        # 	add a

        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = .loop
        # Stack operation: push de
        # Jump to hl  #  call trade func, which will return to the top of the loop
        # .done

        # Stack operation: pop af
        # 	ldh [hSCX], a

        # Stack operation: pop af
        # 	ldh [hSCY], a

        # Stack operation: pop af
        # 	ld [wOptions], a

        return
        # 

        # MACRO addtradefunc

        # LABEL: \1TradeFunc:
        # 	dw \1

        # ENDM

        # 

        # MACRO tradefunc

        # 	db (\1TradeFunc - TradeFuncPointerTable) / 2

        # ENDM

        # 

        # ; The functions in the sequences below are executed in order by TradeFuncCommon.

        # ; They are from opposite perspectives. The external clock one makes use of

        # ; Trade_SwapNames to swap the player and enemy names for some functions.

        # 

        # LABEL: InternalClockTradeFuncSequence
        # 	tradefunc LoadTradingGFXAndMonNames

        # 	tradefunc Trade_ShowPlayerMon

        # 	tradefunc Trade_DrawOpenEndOfLinkCable

        # 	tradefunc Trade_AnimateBallEnteringLinkCable

        # 	tradefunc Trade_AnimLeftToRight

        # 	tradefunc Trade_Delay100

        # 	tradefunc Trade_ShowClearedWindow

        # 	tradefunc PrintTradeWentToText

        # 	tradefunc PrintTradeForSendsText

        # 	tradefunc PrintTradeFarewellText

        # 	tradefunc Trade_AnimRightToLeft

        # 	tradefunc Trade_ShowClearedWindow

        # 	tradefunc Trade_DrawOpenEndOfLinkCable

        # 	tradefunc Trade_ShowEnemyMon

        # 	tradefunc Trade_Delay100

        # 	tradefunc Trade_Cleanup

        # 	db -1 ; end

        # 

        # LABEL: ExternalClockTradeFuncSequence
        # 	tradefunc LoadTradingGFXAndMonNames

        # 	tradefunc Trade_ShowClearedWindow

        # 	tradefunc PrintTradeWillTradeText

        # 	tradefunc PrintTradeFarewellText

        # 	tradefunc Trade_SwapNames

        # 	tradefunc Trade_AnimLeftToRight

        # 	tradefunc Trade_SwapNames

        # 	tradefunc Trade_ShowClearedWindow

        # 	tradefunc Trade_DrawOpenEndOfLinkCable

        # 	tradefunc Trade_ShowEnemyMon

        # 	tradefunc Trade_SlideTextBoxOffScreen

        # 	tradefunc Trade_ShowPlayerMon

        # 	tradefunc Trade_DrawOpenEndOfLinkCable

        # 	tradefunc Trade_AnimateBallEnteringLinkCable

        # 	tradefunc Trade_SwapNames

        # 	tradefunc Trade_AnimRightToLeft

        # 	tradefunc Trade_SwapNames

        # 	tradefunc Trade_Delay100

        # 	tradefunc Trade_ShowClearedWindow

        # 	tradefunc PrintTradeWentToText

        # 	tradefunc Trade_Cleanup

        # 	db -1 ; end

        # 

        # LABEL: TradeFuncPointerTable
        # 	addtradefunc LoadTradingGFXAndMonNames

        # 	addtradefunc Trade_ShowPlayerMon

        # 	addtradefunc Trade_DrawOpenEndOfLinkCable

        # 	addtradefunc Trade_AnimateBallEnteringLinkCable

        # 	addtradefunc Trade_ShowEnemyMon

        # 	addtradefunc Trade_AnimLeftToRight

        # 	addtradefunc Trade_AnimRightToLeft

        # 	addtradefunc Trade_Delay100

        # 	addtradefunc Trade_ShowClearedWindow

        # 	addtradefunc PrintTradeWentToText

        # 	addtradefunc PrintTradeForSendsText

        # 	addtradefunc PrintTradeFarewellText

        # 	addtradefunc PrintTradeTakeCareText

        # 	addtradefunc PrintTradeWillTradeText

        # 	addtradefunc Trade_Cleanup

        # 	addtradefunc Trade_SlideTextBoxOffScreen

        # 	addtradefunc Trade_SwapNames

        # 

        # LABEL: Trade_Delay100
        self.C = 100
        # Jump to DelayFrames
        # 

        # LABEL: Trade_CopyTileMapToVRAM
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # LABEL: Trade_Delay80
        self.C = 80
        # Jump to DelayFrames
        # 

        # LABEL: Trade_ClearTileMap
        # 	hlcoord 0, 0

        self.BC = SCREEN_AREA
        self.A = " "
        # Jump to FillMemory
        # 

        # LABEL: LoadTradingGFXAndMonNames
        # self.Trade_ClearTileMap()
        # self.DisableLCD()
        self.HL = TradingAnimationGraphics
        self.DE = vChars2 tile $31
        self.BC = TradingAnimationGraphicsEnd - TradingAnimationGraphics
        self.A = BANK(TradingAnimationGraphics)
        # self.FarCopyData2()
        self.HL = TradingAnimationGraphics2
        self.DE = vSprites tile $7c
        self.BC = TradingAnimationGraphics2End - TradingAnimationGraphics2
        self.A = BANK(TradingAnimationGraphics2)
        # self.FarCopyData2()
        self.HL = vBGMap0
        self.BC = 2 * TILEMAP_AREA
        self.A = " "
        # self.FillMemory()
        # self.ClearSprites()
        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.A = [wOnSGB]
        self.A = self.A & self.A
        self.A = 0xe4  #  non-SGB OBP0
        # Jump to z, .next
        self.A = 0xf0  #  SGB OBP0
        # .next

        # 	ldh [rOBP0], a

        # self.EnableLCD()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = [wTradedPlayerMonSpecies]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.HL = wNameBuffer
        self.DE = wStringBuffer
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.A = [wTradedEnemyMonSpecies]
        # 	ld [wNamedObjectIndex], a

        # Jump to GetMonName
        # 

        # LABEL: Trade_LoadMonPartySpriteGfx
        self.A = %11010000
        # 	ldh [rOBP1], a

        # 	farjp LoadMonPartySpriteGfx

        # 

        # LABEL: Trade_SwapNames
        self.HL = wPlayerName
        self.DE = wBuffer
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wLinkEnemyTrainerName
        self.DE = wPlayerName
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wBuffer
        self.DE = wLinkEnemyTrainerName
        self.BC = 0xNAME_LENGT
        # Jump to CopyData
        # 

        # LABEL: Trade_Cleanup
        self.A = 0
        # self.LoadGBPal()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        return
        # 

        # LABEL: Trade_ShowPlayerMon
        self.A = LCDC_ON | LCDC_WIN_9800 | LCDC_WIN_ON | LCDC_BLOCK21 | LCDC_BG_9C00 | LCDC_OBJ_8 | LCDC_OBJ_ON | LCDC_BG_ON
        # 	ldh [rLCDC], a

        self.A = 0x50
        # 	ldh [hWY], a

        self.A = 0x86
        # 	ldh [rWX], a

        # 	ldh [hSCX], a

        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	hlcoord 4, 0

        self.B = 6
        self.C = 10
        # self.TextBoxBorder()
        # self.Trade_PrintPlayerMonInfoText()
        self.B = HIGH(vBGMap0)
        # self.CopyScreenTileBufferToVRAM()
        # self.ClearScreen()
        self.A = [wTradedPlayerMonSpecies]
        # self.Trade_LoadMonSprite()
        self.A = 0x7e
        # .slideScreenLoop

        # Stack operation: push af
        # self.DelayFrame()
        # Stack operation: pop af
        # 	ldh [rWX], a

        # 	ldh [hSCX], a

        self.A = (self.A - 1) & 0xFF
        self.A = (self.A - 1) & 0xFF
        self.A = self.A & self.A
        # Jump to nz, .slideScreenLoop
        # self.Trade_Delay80()
        self.A = TRADE_BALL_POOF_ANIM
        # self.Trade_ShowAnimation()
        self.A = TRADE_BALL_DROP_ANIM
        # self.Trade_ShowAnimation()  #  clears mon pic
        self.A = [wTradedPlayerMonSpecies]
        # self.PlayCry()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # LABEL: Trade_DrawOpenEndOfLinkCable
        # self.Trade_ClearTileMap()
        self.B = HIGH(vBGMap0)
        # self.CopyScreenTileBufferToVRAM()
        self.B = SET_PAL_GENERIC
        # self.RunPaletteCommand()
        # 

        # ; This function call is pointless. It just copies blank tiles to VRAM that was

        # ; already filled with blank tiles.

        self.HL = vBGMap1 + $8c
        # self.Trade_CopyCableTilesOffScreen()
        # 

        self.A = 0xa0
        # 	ldh [hSCX], a

        # self.DelayFrame()
        self.A = LCDC_ON | LCDC_WIN_9800 | LCDC_WIN_OFF | LCDC_BLOCK21 | LCDC_BG_9C00 | LCDC_OBJ_8 | LCDC_OBJ_ON | LCDC_BG_ON
        # 	ldh [rLCDC], a

        # 	hlcoord 6, 2

        self.B = TILEMAP_LINK_CABLE
        # self.CopyTileIDsFromList_ZeroBaseTileID()
        # self.Trade_CopyTileMapToVRAM()
        self.A = SFX_HEAL_HP
        # self.PlaySound()
        self.C = 20
        # .loop

        # 	ldh a, [hSCX]

        # 	add 4

        # 	ldh [hSCX], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: Trade_AnimateBallEnteringLinkCable
        self.A = TRADE_BALL_SHAKE_ANIM
        # self.Trade_ShowAnimation()
        self.C = 10
        # self.DelayFrames()
        self.A = %11100100
        # 	ldh [rOBP0], a

        self.A = 0
        # 	ld [wLinkCableAnimBulgeToggle], a

        # 	lb bc, $20, $60

        # .moveBallInsideLinkCableLoop

        # Stack operation: push bc
        self.A = 0
        self.DE = Trade_BallInsideLinkCableOAMBlock
        # self.WriteOAMBlock()
        self.A = [wLinkCableAnimBulgeToggle]
        # 	xor $1

        # 	ld [wLinkCableAnimBulgeToggle], a

        # 	add $7e

        self.HL = wShadowOAMSprite00TileID
        self.DE = 4
        self.C = self.E
        # .cycleLinkCableBulgeTile

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .cycleLinkCableBulgeTile
        # self.Delay3()
        # Stack operation: pop bc
        self.A = self.C
        # 	add $4

        self.C = self.A
        # Compare A with $a0
        # Jump to nc, .ballSpriteReachedEdgeOfScreen
        self.A = SFX_TINK
        # self.PlaySound()
        # Jump to .moveBallInsideLinkCableLoop
        # .ballSpriteReachedEdgeOfScreen

        # self.ClearSprites()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.ClearScreen()
        self.B = HIGH(vBGMap0)
        # self.CopyScreenTileBufferToVRAM()
        # self.Delay3()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # LABEL: Trade_BallInsideLinkCableOAMBlock
        # 	db $7e, 0

        # 	db $7e, OAM_XFLIP

        # 	db $7e, OAM_YFLIP

        # 	db $7e, OAM_XFLIP | OAM_YFLIP

        # 

        # LABEL: Trade_ShowEnemyMon
        self.A = TRADE_BALL_TILT_ANIM
        # self.Trade_ShowAnimation()
        # self.Trade_ShowClearedWindow()
        # 	hlcoord 4, 10

        self.B = 6
        self.C = 10
        # self.TextBoxBorder()
        # self.Trade_PrintEnemyMonInfoText()
        # self.Trade_CopyTileMapToVRAM()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = [wTradedEnemyMonSpecies]
        # self.Trade_LoadMonSprite()
        self.A = TRADE_BALL_POOF_ANIM
        # self.Trade_ShowAnimation()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = [wTradedEnemyMonSpecies]
        # self.PlayCry()
        # self.Trade_Delay100()
        # 	hlcoord 4, 10

        # 	lb bc, 8, 12

        # self.ClearScreenArea()
        # Jump to PrintTradeTakeCareText
        # 

        # LABEL: Trade_AnimLeftToRight
        # ; Animates the mon moving from the left GB to the right one.

        # self.Trade_InitGameboyTransferGfx()
        self.A = 0x1
        # 	ld [wTradedMonMovingRight], a

        self.A = %11100100
        # 	ldh [rOBP0], a

        self.A = 0x54
        # 	ld [wBaseCoordX], a

        self.A = 0x1c
        # 	ld [wBaseCoordY], a

        self.A = [wLeftGBMonSpecies]
        # 	ld [wMonPartySpriteSpecies], a

        # self.Trade_WriteCircledMonOAM()
        # self.Trade_DrawLeftGameboy()
        # self.Trade_CopyTileMapToVRAM()
        # self.Trade_DrawCableAcrossScreen()
        self.HL = vBGMap1 + $8c
        # self.Trade_CopyCableTilesOffScreen()
        self.B = 0x6
        # self.Trade_AnimMonMoveHorizontal()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Trade_DrawCableAcrossScreen()
        self.B = 0x4
        # self.Trade_AnimMonMoveHorizontal()
        # self.Trade_DrawRightGameboy()
        self.B = 0x6
        # self.Trade_AnimMonMoveHorizontal()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Trade_AnimMonMoveVertical()
        # Jump to ClearSprites
        # 

        # LABEL: Trade_AnimRightToLeft
        # ; Animates the mon moving from the right GB to the left one.

        # self.Trade_InitGameboyTransferGfx()
        self.A = 0
        # 	ld [wTradedMonMovingRight], a

        self.A = 0x64
        # 	ld [wBaseCoordX], a

        self.A = 0x44
        # 	ld [wBaseCoordY], a

        self.A = [wRightGBMonSpecies]
        # 	ld [wMonPartySpriteSpecies], a

        # self.Trade_WriteCircledMonOAM()
        # self.Trade_DrawRightGameboy()
        # self.Trade_CopyTileMapToVRAM()
        # self.Trade_DrawCableAcrossScreen()
        self.HL = vBGMap1 + $94
        # self.Trade_CopyCableTilesOffScreen()
        # self.Trade_AnimMonMoveVertical()
        self.B = 0x6
        # self.Trade_AnimMonMoveHorizontal()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Trade_DrawCableAcrossScreen()
        self.B = 0x4
        # self.Trade_AnimMonMoveHorizontal()
        # self.Trade_DrawLeftGameboy()
        self.B = 0x6
        # self.Trade_AnimMonMoveHorizontal()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # Jump to ClearSprites
        # 

        # LABEL: Trade_InitGameboyTransferGfx
        # ; Initialises the graphics for showing a mon moving between gameboys.

        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.ClearScreen()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Trade_LoadMonPartySpriteGfx()
        # self.DelayFrame()
        self.A = LCDC_ON | LCDC_WIN_9800 | LCDC_WIN_ON | LCDC_BLOCK21 | LCDC_BG_9C00 | LCDC_OBJ_8 | LCDC_OBJ_ON | LCDC_BG_ON
        # 	ldh [rLCDC], a

        self.A = 0
        # 	ldh [hSCX], a

        self.A = 0x90
        # 	ldh [hWY], a

        return
        # 

        # LABEL: Trade_DrawLeftGameboy
        # self.Trade_ClearTileMap()
        # 

        # ; draw link cable

        # 	hlcoord 11, 4

        self.A = 0x5d
        # 	ld [hli], a

        self.A = 0x5e
        self.C = 8
        # .loop

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # 

        # ; draw gameboy pic

        # 	hlcoord 5, 3

        self.B = TILEMAP_GAME_BOY
        # self.CopyTileIDsFromList_ZeroBaseTileID()
        # 

        # ; draw text box with player name below gameboy pic

        # 	hlcoord 4, 12

        self.B = 2
        self.C = 7
        # self.TextBoxBorder()
        # 	hlcoord 5, 14

        self.DE = wPlayerName
        # self.PlaceString()
        # 

        # Jump to DelayFrame
        # 

        # LABEL: Trade_DrawRightGameboy
        # self.Trade_ClearTileMap()
        # 

        # ; draw horizontal segment of link cable

        # 	hlcoord 0, 4

        self.A = 0x5e
        self.C = 0xe
        # .loop

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # 

        # ; draw vertical segment of link cable

        self.A = 0x5f
        # 	ld [hl], a

        self.DE = 0xSCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF
        self.A = 0x61
        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.A = 0x60
        # 	ld [hld], a

        self.A = 0x5d
        # 	ld [hl], a

        # 

        # ; draw gameboy pic

        # 	hlcoord 7, 8

        self.B = TILEMAP_GAME_BOY
        # self.CopyTileIDsFromList_ZeroBaseTileID()
        # 

        # ; draw text box with enemy name above link cable

        # 	hlcoord 6, 0

        self.B = 2
        self.C = 7
        # self.TextBoxBorder()
        # 	hlcoord 7, 2

        self.DE = wLinkEnemyTrainerName
        # self.PlaceString()
        # 

        # Jump to DelayFrame
        # 

        # LABEL: Trade_DrawCableAcrossScreen
        # ; Draws the link cable across the screen.

        # self.Trade_ClearTileMap()
        # 	hlcoord 0, 4

        self.A = 0x5e
        self.C = 0xSCREEN_WIDT
        # .loop

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: Trade_CopyCableTilesOffScreen
        # ; This is used to copy the link cable tiles off screen so that the cable

        # ; continues when the screen is scrolled.

        # Stack operation: push hl
        # 	hlcoord 0, 4

        # self.CopyToRedrawRowOrColumnSrcTiles()
        # Stack operation: pop hl
        self.A = self.H
        # 	ldh [hRedrawRowOrColumnDest + 1], a

        self.A = self.L
        # 	ldh [hRedrawRowOrColumnDest], a

        self.A = REDRAW_ROW
        # 	ldh [hRedrawRowOrColumnMode], a

        self.C = 10
        # Jump to DelayFrames
        # 

        # LABEL: Trade_AnimMonMoveHorizontal
        # ; Animates the mon going through the link cable horizontally over a distance of

        # ; b 16-pixel units.

        self.A = [wTradedMonMovingRight]
        self.E = self.A
        self.D = 0x8
        # .scrollLoop

        self.A = self.E
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .movingRight
        # ; moving left

        # 	ldh a, [hSCX]

        self.A = (self.A - $2) & 0xFF
        # Jump to .next
        # .movingRight

        # 	ldh a, [hSCX]

        # 	add $2

        # .next

        # 	ldh [hSCX], a

        # self.DelayFrame()
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .scrollLoop
        # self.Trade_AnimCircledMon()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, Trade_AnimMonMoveHorizontal
        return
        # 

        # LABEL: Trade_AnimCircledMon
        # ; Cycles between the two animation frames of the mon party sprite, cycles

        # ; between a circle and an oval around the mon sprite, and makes the cable flash.

        # Stack operation: push de
        # Stack operation: push bc
        # Stack operation: push hl
        # 	ldh a, [rBGP]

        # 	xor $3c ; make link cable flash

        # 	ldh [rBGP], a

        self.HL = wShadowOAMSprite00TileID
        self.DE = 0x4
        self.C = 0x14
        # .loop

        self.A = [hl]
        # 	xor ICONOFFSET

        # 	ld [hl], a

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Stack operation: pop hl
        # Stack operation: pop bc
        # Stack operation: pop de
        return
        # 

        # LABEL: Trade_WriteCircledMonOAM
        # 	farcall WriteMonPartySpriteOAMBySpecies

        # self.Trade_WriteCircleOAMBlock()
        # 

        # LABEL: Trade_AddOffsetsToOAMCoords
        self.HL = wShadowOAM
        self.C = 0x14
        # .loop

        self.A = [wBaseCoordY]
        # 	add [hl]

        # 	ld [hli], a

        self.A = [wBaseCoordX]
        # 	add [hl]

        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: Trade_AnimMonMoveVertical
        # ; Animates the mon going through the link cable vertically as well as

        # ; horizontally for a bit. The last bit of horizontal movement (when moving

        # ; right) or the first bit of horizontal movement (when moving left) are done

        # ; here instead of Trade_AnimMonMoveHorizontal because this function moves the

        # ; sprite itself rather than scrolling the screen around the sprite. Moving the

        # ; sprite itself is necessary because the vertical segment of the link cable is

        # ; to the right of the screen position that the mon sprite has when

        # ; Trade_AnimMonMoveHorizontal is executing.

        self.A = [wTradedMonMovingRight]
        self.A = self.A & self.A
        # Jump to z, .movingLeft
        # ; moving right

        # 	lb bc, 4, 0 ; move right

        # self..doAnim()
        # 	lb bc, 0, 10 ; move down

        # Jump to .doAnim
        # .movingLeft

        # 	lb bc, 0, -10 ; move up

        # self..doAnim()
        # 	lb bc, -4, 0 ; move left

        # .doAnim

        self.A = self.B
        # 	ld [wBaseCoordX], a

        self.A = self.C
        # 	ld [wBaseCoordY], a

        self.D = 0x4
        # .loop

        # self.Trade_AddOffsetsToOAMCoords()
        # self.Trade_AnimCircledMon()
        self.C = 8
        # self.DelayFrames()
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: Trade_WriteCircleOAMBlock
        # ; Writes the OAM blocks for the circle around the traded mon as it passes

        # ; the link cable.

        self.HL = Trade_CircleOAMBlocks
        self.C = 4
        self.A = 0
        # .loop

        # Stack operation: push bc
        self.E = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.D = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.C = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.B = [hl]
        self.HL = (self.HL + 1) & 0xFF
        # Stack operation: push hl
        self.A = (self.A + 1) & 0xFF
        # Stack operation: push af
        # self.WriteOAMBlock()
        # Stack operation: pop af
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # MACRO trade_circle_oam_block

        # 	; oam block pointer, upper-left x coord, upper-left y coord

        # 	dw \1

        # 	db \2, \3

        # ENDM

        # 

        # LABEL: Trade_CircleOAMBlocks
        # 	trade_circle_oam_block .OAMBlock0,  8,  8

        # 	trade_circle_oam_block .OAMBlock1, 24,  8

        # 	trade_circle_oam_block .OAMBlock2,  8, 24

        # 	trade_circle_oam_block .OAMBlock3, 24, 24

        # 

        # LABEL: .OAMBlock0
        # 	db ICON_TRADEBUBBLE << 2 + 0, OAM_PAL1

        # 	db ICON_TRADEBUBBLE << 2 + 1, OAM_PAL1

        # 	db ICON_TRADEBUBBLE << 2 + 2, OAM_PAL1

        # 	db ICON_TRADEBUBBLE << 2 + 3, OAM_PAL1

        # 

        # LABEL: .OAMBlock1
        # 	db ICON_TRADEBUBBLE << 2 + 1, OAM_PAL1 | OAM_XFLIP

        # 	db ICON_TRADEBUBBLE << 2 + 0, OAM_PAL1 | OAM_XFLIP

        # 	db ICON_TRADEBUBBLE << 2 + 3, OAM_PAL1 | OAM_XFLIP

        # 	db ICON_TRADEBUBBLE << 2 + 2, OAM_PAL1 | OAM_XFLIP

        # 

        # LABEL: .OAMBlock2
        # 	db ICON_TRADEBUBBLE << 2 + 2, OAM_PAL1 | OAM_YFLIP

        # 	db ICON_TRADEBUBBLE << 2 + 3, OAM_PAL1 | OAM_YFLIP

        # 	db ICON_TRADEBUBBLE << 2 + 0, OAM_PAL1 | OAM_YFLIP

        # 	db ICON_TRADEBUBBLE << 2 + 1, OAM_PAL1 | OAM_YFLIP

        # 

        # LABEL: .OAMBlock3
        # 	db ICON_TRADEBUBBLE << 2 + 3, OAM_PAL1 | OAM_XFLIP | OAM_YFLIP

        # 	db ICON_TRADEBUBBLE << 2 + 2, OAM_PAL1 | OAM_XFLIP | OAM_YFLIP

        # 	db ICON_TRADEBUBBLE << 2 + 1, OAM_PAL1 | OAM_XFLIP | OAM_YFLIP

        # 	db ICON_TRADEBUBBLE << 2 + 0, OAM_PAL1 | OAM_XFLIP | OAM_YFLIP

        # 

        # ; a = species

        # LABEL: Trade_LoadMonSprite
        # 	ld [wCurPartySpecies], a

        # 	ld [wCurSpecies], a

        # 	ld [wWholeScreenPaletteMonSpecies], a

        self.B = SET_PAL_POKEMON_WHOLE_SCREEN
        self.C = 0
        # self.RunPaletteCommand()
        # 	ldh a, [hAutoBGTransferEnabled]

        # 	xor $1

        # 	ldh [hAutoBGTransferEnabled], a

        # self.GetMonHeader()
        # 	hlcoord 7, 2

        # self.LoadFlippedFrontSpriteByMonIndex()
        self.C = 10
        # Jump to DelayFrames
        # 

        # LABEL: Trade_ShowClearedWindow
        # ; clears the window and covers the BG entirely with the window

        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.ClearScreen()
        self.A = LCDC_DEFAULT
        # 	ldh [rLCDC], a

        self.A = 0x7
        # 	ldh [rWX], a

        self.A = 0
        # 	ldh [hWY], a

        self.A = 0x90
        # 	ldh [hSCX], a

        return
        # 

        # LABEL: Trade_SlideTextBoxOffScreen
        # ; Slides the window right until it's off screen. The window usually just has

        # ; a text box at the bottom when this is called. However, when this is called

        # ; after Trade_ShowEnemyMon in the external clock sequence, there is a mon pic

        # ; above the text box and it is also scrolled off the screen.

        self.C = 50
        # self.DelayFrames()
        # .loop

        # self.DelayFrame()
        # 	ldh a, [rWX]

        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # 	ldh [rWX], a

        # Compare A with $a1
        # Jump to nz, .loop
        # self.Trade_ClearTileMap()
        self.C = 10
        # self.DelayFrames()
        self.A = 0x7
        # 	ldh [rWX], a

        return
        # 

        # LABEL: PrintTradeWentToText
        self.HL = TradeWentToText
        # self.PrintText()
        self.C = 200
        # self.DelayFrames()
        # Jump to Trade_SlideTextBoxOffScreen
        # 

        # LABEL: TradeWentToText
        # 	text_far _TradeWentToText

        # 	text_end

        # 

        # LABEL: PrintTradeForSendsText
        self.HL = TradeForText
        # self.PrintText()
        # self.Trade_Delay80()
        self.HL = TradeSendsText
        # self.PrintText()
        # Jump to Trade_Delay80
        # 

        # LABEL: TradeForText
        # 	text_far _TradeForText

        # 	text_end

        # 

        # LABEL: TradeSendsText
        # 	text_far _TradeSendsText

        # 	text_end

        # 

        # LABEL: PrintTradeFarewellText
        self.HL = TradeWavesFarewellText
        # self.PrintText()
        # self.Trade_Delay80()
        self.HL = TradeTransferredText
        # self.PrintText()
        # self.Trade_Delay80()
        # Jump to Trade_SlideTextBoxOffScreen
        # 

        # LABEL: TradeWavesFarewellText
        # 	text_far _TradeWavesFarewellText

        # 	text_end

        # 

        # LABEL: TradeTransferredText
        # 	text_far _TradeTransferredText

        # 	text_end

        # 

        # LABEL: PrintTradeTakeCareText
        self.HL = TradeTakeCareText
        # self.PrintText()
        # Jump to Trade_Delay80
        # 

        # LABEL: TradeTakeCareText
        # 	text_far _TradeTakeCareText

        # 	text_end

        # 

        # LABEL: PrintTradeWillTradeText
        self.HL = TradeWillTradeText
        # self.PrintText()
        # self.Trade_Delay80()
        self.HL = TradeforText
        # self.PrintText()
        # Jump to Trade_Delay80
        # 

        # LABEL: TradeWillTradeText
        # 	text_far _TradeWillTradeText

        # 	text_end

        # 

        # LABEL: TradeforText
        # 	text_far _TradeforText

        # 	text_end

        # 

        # LABEL: Trade_ShowAnimation
        # 	ld [wAnimationID], a

        self.A = 0
        # 	ld [wAnimationType], a

        # 	predef_jump MoveAnimation


