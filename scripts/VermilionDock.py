class Z80_scripts_VermilionDock:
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
        # LABEL: VermilionDock_Script
        # self.EnableAutoTextBoxDrawing()
        # 	CheckEventHL EVENT_STARTED_WALKING_OUT_OF_DOCK

        # Jump to nz, .walking_out_of_dock
        # 	CheckEventReuseHL EVENT_GOT_HM01

        # 	ret z

        self.A = [wDestinationWarpID]
        # Compare A with $1
        # 	ret nz

        # 	CheckEventReuseHL EVENT_SS_ANNE_LEFT

        # Jump to z, VermilionDockSSAnneLeavesScript
        # 	SetEventReuseHL EVENT_STARTED_WALKING_OUT_OF_DOCK

        # self.Delay3()
        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.HL = wSimulatedJoypadStatesEnd
        self.A = PAD_UP
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        self.A = 0x3
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = 0
        # 	ld [wSpritePlayerStateData2MovementByte1], a

        # 	ld [wOverrideSimulatedJoypadStatesMask], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wJoyIgnore], a

        return
        # .walking_out_of_dock

        # 	CheckEventAfterBranchReuseHL EVENT_WALKED_OUT_OF_DOCK, EVENT_STARTED_WALKING_OUT_OF_DOCK

        # 	ret nz

        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # 	ld [wJoyIgnore], a

        # 	SetEventReuseHL EVENT_WALKED_OUT_OF_DOCK

        return
        # 

        # LABEL: VermilionDockSSAnneLeavesScript
        # 	SetEventForceReuseHL EVENT_SS_ANNE_LEFT

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wJoyIgnore], a

        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.C = BANK(Music_Surfing)
        self.A = MUSIC_SURFING
        # self.PlayMusic()
        # 	farcall LoadSmokeTileFourTimes

        self.A = 0
        # 	ld [wSpritePlayerStateData1ImageIndex], a

        self.C = 120
        # self.DelayFrames()
        self.B = HIGH(vBGMap1)
        # self.CopyScreenTileBufferToVRAM()
        # 	hlcoord 0, 10

        self.BC = SCREEN_WIDTH * 6
        self.A = 0x14  #  water tile
        # self.FillMemory()
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	ld [wSSAnneSmokeDriftAmount], a

        # 	ldh [rOBP1], a

        self.A = 88
        # 	ld [wSSAnneSmokeX], a

        self.HL = wMapViewVRAMPointer
        self.C = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.B = [hl]
        # Stack operation: push bc
        # Stack operation: push hl
        self.A = SFX_SS_ANNE_HORN
        # self.PlaySoundWaitForCurrent()
        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a

        self.D = 0x0
        self.E = 0x8
        # .shift_columns_up

        self.HL = 0x2
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.L
        # 	ld [wMapViewVRAMPointer], a

        self.A = self.H
        # 	ld [wMapViewVRAMPointer + 1], a

        # Stack operation: push hl
        # Stack operation: push de
        # self.ScheduleEastColumnRedraw()
        # self.VermilionDock_EmitSmokePuff()
        # Stack operation: pop de
        self.B = 0x10
        # .smoke_puff_drift_loop

        # self.VermilionDock_AnimSmokePuffDriftRight()
        self.C = 0x8
        # .delay_between_drifts

        # self.VermilionDock_SyncScrollWithLY()
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .delay_between_drifts
        self.D = (self.D + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .smoke_puff_drift_loop
        # Stack operation: pop bc
        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .shift_columns_up
        self.A = 0
        # 	ldh [rWY], a

        # 	ldh [hWY], a

        # self.VermilionDock_EraseSSAnne()
        self.A = 0x90
        # 	ldh [hWY], a

        self.A = 0x1
        # 	ld [wUpdateSpritesEnabled], a

        # Stack operation: pop hl
        # Stack operation: pop bc
        # 	ld [hl], b

        self.HL = (self.HL - 1) & 0xFF
        # 	ld [hl], c

        # self.LoadPlayerSpriteGraphics()
        self.HL = wNumberOfWarps
        # 	dec [hl]

        return
        # 

        # LABEL: VermilionDock_AnimSmokePuffDriftRight
        # Stack operation: push bc
        # Stack operation: push de
        self.HL = wShadowOAMSprite04XCoord
        self.A = [wSSAnneSmokeDriftAmount]
        # 	swap a

        self.C = self.A
        self.DE = 4
        # .drift_loop

        # 	inc [hl]

        # 	inc [hl]

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .drift_loop
        # Stack operation: pop de
        # Stack operation: pop bc
        return
        # 

        # LABEL: VermilionDock_EmitSmokePuff
        # ; new smoke puff above the S.S. Anne's front smokestack

        self.A = [wSSAnneSmokeX]
        self.A = (self.A - 16) & 0xFF
        # 	ld [wSSAnneSmokeX], a

        self.C = self.A
        self.B = 100  #  Y
        self.A = [wSSAnneSmokeDriftAmount]
        self.A = (self.A + 1) & 0xFF
        # 	ld [wSSAnneSmokeDriftAmount], a

        self.A = 0x1
        self.DE = VermilionDockOAMBlock
        # self.WriteOAMBlock()
        return
        # 

        # LABEL: VermilionDockOAMBlock
        # ; tile ID, attributes

        # 	db $fc, OAM_PAL1

        # 	db $fd, OAM_PAL1

        # 	db $fe, OAM_PAL1

        # 	db $ff, OAM_PAL1

        # 

        # LABEL: VermilionDock_SyncScrollWithLY
        self.H = self.D
        self.L = 0x50
        # self..sync_scroll_ly()
        self.H = 0x0
        self.L = 0x80
        # .sync_scroll_ly

        # 	ldh a, [rLY]

        # Compare A with l
        # Jump to nz, .sync_scroll_ly
        self.A = self.H
        # 	ldh [rSCX], a

        # .wait_for_ly_match

        # 	ldh a, [rLY]

        # Compare A with h
        # Jump to z, .wait_for_ly_match
        return
        # 

        # LABEL: VermilionDock_EraseSSAnne
        # ; Fill the area the S.S. Anne occupies in BG map 0 with water tiles.

        self.HL = wVermilionDockTileMapBuffer
        self.BC = wVermilionDockTileMapBufferEnd - wVermilionDockTileMapBuffer
        self.A = 0x14  #  water tile
        # self.FillMemory()
        # 	hlbgcoord 0, 10

        self.DE = wVermilionDockTileMapBuffer
        # 	lb bc, BANK(wVermilionDockTileMapBuffer), 12

        # self.CopyVideoData()
        # 

        # ; Replace the blocks of the lower half of the ship with water blocks. This

        # ; leaves the upper half alone, but that doesn't matter because replacing any of

        # ; the blocks is unnecessary because the blocks the ship occupies are south of

        # ; the player and won't be redrawn when the player automatically walks north and

        # ; exits the map. This code could be removed without affecting anything.

        # 	hlowcoord 5, 2, VERMILION_DOCK_WIDTH

        self.A = 0xd  #  water block
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # 

        self.A = SFX_SS_ANNE_HORN
        # self.PlaySound()
        self.C = 120
        # self.DelayFrames()
        return
        # 

        # LABEL: VermilionDock_TextPointers
        # 	def_text_pointers

        # 	dw_const VermilionDockUnusedText, TEXT_VERMILIONDOCK_UNUSED

        # 

        # LABEL: VermilionDockUnusedText
        # 	text_far _VermilionDockUnusedText

        # 	text_end


