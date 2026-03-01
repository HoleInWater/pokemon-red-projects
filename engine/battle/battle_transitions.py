class Z80_engine_battle_battle_transitions:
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
        # LABEL: BattleTransition
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        self.A = 0
        # 	ldh [hWY], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wUpdateSpritesEnabled], a

        # self.DelayFrame()
        # 

        # ; Determine which OAM block is being used by the enemy trainer sprite (if there

        # ; is one).

        self.HL = wSpritePlayerStateData1ImageIndex
        # 	ldh a, [hSpriteIndex] ; enemy trainer sprite index (0 if wild battle)

        self.C = self.A
        self.B = 0
        self.DE = 0x10
        # .loop1

        self.A = [hl]
        # Compare A with $ff
        # Jump to z, .skip1
        self.B = (self.B + 1) & 0xFF
        # .skip1

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop1
        # 

        # ; Clear OAM except for the blocks used by the player and enemy trainer sprites.

        self.HL = wShadowOAMSprite04
        self.C = 9
        # .loop2

        self.A = self.B
        # 	swap a

        # Compare A with l
        # Jump to z, .skip2  #  skip clearing the block if the enemy trainer is using it
        # Stack operation: push hl
        # Stack operation: push bc
        self.BC = 0x10
        self.A = 0
        # self.FillMemory()
        # Stack operation: pop bc
        # Stack operation: pop hl
        # .skip2

        self.DE = 0x10
        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop2
        # 

        # self.Delay3()
        # self.LoadBattleTransitionTile()
        self.BC = 0
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to z, .linkBattle
        # self.GetBattleTransitionID_WildOrTrainer()
        # self.GetBattleTransitionID_CompareLevels()
        # self.GetBattleTransitionID_IsDungeonMap()
        # .linkBattle

        self.HL = BattleTransitions
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Jump to hl
        # 

        # 	const_def

        # 	const BIT_TRAINER_BATTLE_TRANSITION  ; 0

        # 	const BIT_STRONGER_BATTLE_TRANSITION ; 1

        # 	const BIT_DUNGEON_BATTLE_TRANSITION  ; 2

        # DEF NUM_BATTLE_TRANSITION_BITS EQU const_value

        # 

        # ; the three GetBattleTransitionID functions set the first

        # ; three bits of c, which determines what transition animation

        # ; to play at the beginning of a battle

        # ; bit 0: set if trainer battle

        # ; bit 1: set if enemy is at least 3 levels higher than player

        # ; bit 2: set if dungeon map

        # LABEL: BattleTransitions
        # 	table_width 2

        # 	dw BattleTransition_DoubleCircle      ; %000

        # 	dw BattleTransition_Spiral            ; %001

        # 	dw BattleTransition_Circle            ; %010

        # 	dw BattleTransition_Spiral            ; %011

        # 	dw BattleTransition_HorizontalStripes ; %100

        # 	dw BattleTransition_Shrink            ; %101

        # 	dw BattleTransition_VerticalStripes   ; %110

        # 	dw BattleTransition_Split             ; %111

        # 	assert_table_length 1 << NUM_BATTLE_TRANSITION_BITS

        # 

        # LABEL: GetBattleTransitionID_WildOrTrainer
        self.A = [wCurOpponent]
        # Compare A with OPP_ID_OFFSET
        # Jump to nc, .trainer
        # 	res BIT_TRAINER_BATTLE_TRANSITION, c

        return
        # .trainer

        # 	set BIT_TRAINER_BATTLE_TRANSITION, c

        return
        # 

        # LABEL: GetBattleTransitionID_CompareLevels
        self.HL = wPartyMon1HP
        # .faintedLoop

        self.A = [hli]
        self.A = self.A | [HL]
        # Jump to nz, .notFainted
        self.DE = wPartyMon2 - (wPartyMon1 + 1)
        self.HL = (self.HL + DE) & 0xFF
        # Jump to .faintedLoop
        # .notFainted

        self.DE = wPartyMon1Level - (wPartyMon1HP + 1)
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        # 	add $3

        self.E = self.A
        self.A = [wCurEnemyLevel]
        self.A = (self.A - self.E) & 0xFF
        # Jump to nc, .highLevelEnemy
        # 	res BIT_STRONGER_BATTLE_TRANSITION, c

        self.A = 1
        # 	ld [wBattleTransitionSpiralDirection], a

        return
        # .highLevelEnemy

        # 	set BIT_STRONGER_BATTLE_TRANSITION, c

        self.A = 0
        # 	ld [wBattleTransitionSpiralDirection], a

        return
        # 

        # LABEL: GetBattleTransitionID_IsDungeonMap
        self.A = [wCurMap]
        self.E = self.A
        self.HL = DungeonMaps1
        # .loop1

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .noMatch1
        # Compare A with e
        # Jump to nz, .loop1
        # .match

        # 	set BIT_DUNGEON_BATTLE_TRANSITION, c

        return
        # .noMatch1

        self.HL = DungeonMaps2
        # .loop2

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .noMatch2
        self.D = self.A
        self.A = [hli]
        # Compare A with e
        # Jump to c, .loop2
        self.A = self.E
        # Compare A with d
        # Jump to nc, .match
        # .noMatch2

        # 	res BIT_DUNGEON_BATTLE_TRANSITION, c

        return
        # 

        # INCLUDE "data/maps/dungeon_maps.asm"

        # 

        # LABEL: LoadBattleTransitionTile
        self.HL = vChars1 tile $7f
        self.DE = BattleTransitionTile
        # 	lb bc, BANK(BattleTransitionTile), 1

        # Jump to CopyVideoData
        # 

        # BattleTransitionTile: INCBIN "gfx/overworld/battle_transition.2bpp"

        # 

        # LABEL: BattleTransition_BlackScreen
        self.A = 0xff
        # 	ldh [rBGP], a

        # 	ldh [rOBP0], a

        # 	ldh [rOBP1], a

        return
        # 

        # ; for non-dungeon trainer battles

        # ; called regardless of mon levels, but does an

        # ; outward spiral if enemy is at least 3 levels

        # ; higher than player and does an inward spiral otherwise

        # LABEL: BattleTransition_Spiral
        self.A = [wBattleTransitionSpiralDirection]
        self.A = self.A & self.A
        # Jump to z, .outwardSpiral
        # self.BattleTransition_InwardSpiral()
        # Jump to .done
        # .outwardSpiral

        # 	hlcoord 10, 10

        self.A = 0x3
        # 	ld [wOutwardSpiralCurrentDirection], a

        self.A = self.L
        # 	ld [wOutwardSpiralTileMapPointer + 1], a

        self.A = self.H
        # 	ld [wOutwardSpiralTileMapPointer], a

        self.B = 120
        # .loop

        self.C = 3
        # .innerLoop

        # Stack operation: push bc
        # self.BattleTransition_OutwardSpiral_()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        # self.DelayFrame()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # .done

        # self.BattleTransition_BlackScreen()
        self.A = 0
        # 	ld [wOutwardSpiralTileMapPointer + 1], a

        # 	ld [wOutwardSpiralTileMapPointer], a

        return
        # 

        # LABEL: BattleTransition_InwardSpiral
        self.A = 7
        # 	ld [wInwardSpiralUpdateScreenCounter], a

        # 	hlcoord 0, 0

        self.C = SCREEN_HEIGHT - 1
        self.DE = 0xSCREEN_WIDT
        # self.BattleTransition_InwardSpiral_()
        self.C = (self.C + 1) & 0xFF
        # Jump to .skip
        # .loop

        self.DE = 0xSCREEN_WIDT
        # self.BattleTransition_InwardSpiral_()
        # .skip

        self.C = (self.C + 1) & 0xFF
        self.DE = 1
        # self.BattleTransition_InwardSpiral_()
        self.C = (self.C - 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        self.DE = 0x-SCREEN_WIDT
        # self.BattleTransition_InwardSpiral_()
        self.C = (self.C + 1) & 0xFF
        self.DE = -1
        # self.BattleTransition_InwardSpiral_()
        self.C = (self.C - 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        self.A = self.C
        self.A = self.A & self.A
        # Jump to nz, .loop
        return
        # 

        # LABEL: BattleTransition_InwardSpiral_
        # Stack operation: push bc
        # .loop

        # 	ld [hl], $ff

        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: push bc
        self.A = [wInwardSpiralUpdateScreenCounter]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .skip
        # self.BattleTransition_TransferDelay3()
        self.A = 7
        # .skip

        # 	ld [wInwardSpiralUpdateScreenCounter], a

        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Stack operation: pop bc
        return
        # 

        # LABEL: BattleTransition_OutwardSpiral_
        self.BC = 0x-SCREEN_WIDT
        self.DE = 0xSCREEN_WIDT
        self.A = [wOutwardSpiralTileMapPointer + 1]
        self.L = self.A
        self.A = [wOutwardSpiralTileMapPointer]
        self.H = self.A
        self.A = [wOutwardSpiralCurrentDirection]
        # Compare A with $0
        # Jump to z, .up
        # Compare A with $1
        # Jump to z, .left
        # Compare A with $2
        # Jump to z, .down
        # Compare A with $3
        # Jump to z, .right
        # .keepSameDirection

        # 	ld [hl], $ff

        # .done

        self.A = self.L
        # 	ld [wOutwardSpiralTileMapPointer + 1], a

        self.A = self.H
        # 	ld [wOutwardSpiralTileMapPointer], a

        return
        # .up

        self.HL = (self.HL - 1) & 0xFF
        self.A = [hl]
        # Compare A with $ff
        # Jump to nz, .changeDirection
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        # Jump to .keepSameDirection
        # .left

        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        # Compare A with $ff
        # Jump to nz, .changeDirection
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL - 1) & 0xFF
        # Jump to .keepSameDirection
        # .down

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with $ff
        # Jump to nz, .changeDirection
        self.HL = (self.HL - 1) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        # Jump to .keepSameDirection
        # .right

        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Compare A with $ff
        # Jump to nz, .changeDirection
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .keepSameDirection
        # .changeDirection

        # 	ld [hl], $ff

        self.A = [wOutwardSpiralCurrentDirection]
        self.A = (self.A + 1) & 0xFF
        # Compare A with $4
        # Jump to nz, .skip
        self.A = 0
        # .skip

        # 	ld [wOutwardSpiralCurrentDirection], a

        # Jump to .done
        # 

        # LABEL: FlashScreen
        # LABEL: BattleTransition_FlashScreen_
        self.HL = BattleTransition_FlashScreenPalettes
        # .loop

        self.A = [hli]
        # Compare A with 1
        # Jump to z, .done
        # 	ldh [rBGP], a

        self.C = 2
        # self.DelayFrames()
        # Jump to .loop
        # .done

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, BattleTransition_FlashScreen_
        return
        # 

        # LABEL: BattleTransition_FlashScreenPalettes
        # 	dc 3, 3, 2, 1

        # 	dc 3, 3, 3, 2

        # 	dc 3, 3, 3, 3

        # 	dc 3, 3, 3, 2

        # 	dc 3, 3, 2, 1

        # 	dc 3, 2, 1, 0

        # 	dc 2, 1, 0, 0

        # 	dc 1, 0, 0, 0

        # 	dc 0, 0, 0, 0

        # 	dc 1, 0, 0, 0

        # 	dc 2, 1, 0, 0

        # 	dc 3, 2, 1, 0

        # 	db 1 ; end

        # 

        # ; used for low level trainer dungeon battles

        # LABEL: BattleTransition_Shrink
        self.C = SCREEN_HEIGHT / 2
        # .loop

        # Stack operation: push bc
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	hlcoord 0, 7

        # 	decoord 0, 8

        self.BC = -SCREEN_WIDTH * 2
        # self.BattleTransition_CopyTiles1()
        # 	hlcoord 0, 10

        # 	decoord 0, 9

        self.BC = SCREEN_WIDTH * 2
        # self.BattleTransition_CopyTiles1()
        # 	hlcoord 8, 0

        # 	decoord 9, 0

        self.BC = -2
        # self.BattleTransition_CopyTiles2()
        # 	hlcoord 11, 0

        # 	decoord 10, 0

        self.BC = 2
        # self.BattleTransition_CopyTiles2()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.C = 6
        # self.DelayFrames()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # self.BattleTransition_BlackScreen()
        self.C = 10
        # Jump to DelayFrames
        # 

        # ; used for high level trainer dungeon battles

        # LABEL: BattleTransition_Split
        self.C = SCREEN_HEIGHT / 2
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # .loop

        # Stack operation: push bc
        # 	hlcoord 0, 16

        # 	decoord 0, 17

        self.BC = -SCREEN_WIDTH * 2
        # self.BattleTransition_CopyTiles1()
        # 	hlcoord 0, 1

        # 	decoord 0, 0

        self.BC = SCREEN_WIDTH * 2
        # self.BattleTransition_CopyTiles1()
        # 	hlcoord 18, 0

        # 	decoord 19, 0

        self.BC = -2
        # self.BattleTransition_CopyTiles2()
        # 	hlcoord 1, 0

        # 	decoord 0, 0

        self.BC = 2
        # self.BattleTransition_CopyTiles2()
        # self.BattleTransition_TransferDelay3()
        # self.Delay3()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # self.BattleTransition_BlackScreen()
        self.C = 10
        # Jump to DelayFrames
        # 

        # LABEL: BattleTransition_CopyTiles1
        self.A = self.C
        # 	ld [wBattleTransitionCopyTilesOffset], a

        self.A = self.B
        # 	ld [wBattleTransitionCopyTilesOffset + 1], a

        self.C = 8
        # .loop1

        # Stack operation: push bc
        # Stack operation: push hl
        # Stack operation: push de
        self.BC = 0xSCREEN_WIDT
        # self.CopyData()
        # Stack operation: pop hl
        # Stack operation: pop de
        self.A = [wBattleTransitionCopyTilesOffset]
        self.C = self.A
        self.A = [wBattleTransitionCopyTilesOffset + 1]
        self.B = self.A
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop1
        self.L = self.E
        self.H = self.D
        self.A = 0xff
        self.C = 0xSCREEN_WIDT
        # .loop2

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop2
        return
        # 

        # LABEL: BattleTransition_CopyTiles2
        self.A = self.C
        # 	ld [wBattleTransitionCopyTilesOffset], a

        self.A = self.B
        # 	ld [wBattleTransitionCopyTilesOffset + 1], a

        self.C = SCREEN_HEIGHT / 2
        # .loop1

        # Stack operation: push bc
        # Stack operation: push hl
        # Stack operation: push de
        self.C = SCREEN_HEIGHT
        # .loop2

        self.A = [hl]
        # 	ld [de], a

        self.A = self.E
        # 	add SCREEN_WIDTH

        # Jump to nc, .noCarry1
        self.D = (self.D + 1) & 0xFF
        # .noCarry1

        self.E = self.A
        self.A = self.L
        # 	add SCREEN_WIDTH

        # Jump to nc, .noCarry2
        self.H = (self.H + 1) & 0xFF
        # .noCarry2

        self.L = self.A
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop2
        # Stack operation: pop hl
        # Stack operation: pop de
        self.A = [wBattleTransitionCopyTilesOffset]
        self.C = self.A
        self.A = [wBattleTransitionCopyTilesOffset + 1]
        self.B = self.A
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop1
        self.L = self.E
        self.H = self.D
        self.DE = 0xSCREEN_WIDT
        self.C = SCREEN_HEIGHT
        # .loop3

        # 	ld [hl], $ff

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop3
        return
        # 

        # ; used for high level wild dungeon battles

        # LABEL: BattleTransition_VerticalStripes
        self.C = SCREEN_HEIGHT
        # 	hlcoord 0, 0

        # 	decoord 1, 17

        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # .loop

        # Stack operation: push bc
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push de
        # self.BattleTransition_VerticalStripes_()
        # Stack operation: pop hl
        # self.BattleTransition_VerticalStripes_()
        # self.BattleTransition_TransferDelay3()
        # Stack operation: pop hl
        self.BC = 0x-SCREEN_WIDT
        self.HL = (self.HL + BC) & 0xFF
        self.E = self.L
        self.D = self.H
        # Stack operation: pop hl
        self.BC = 0xSCREEN_WIDT
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Jump to BattleTransition_BlackScreen
        # 

        # LABEL: BattleTransition_VerticalStripes_
        self.C = SCREEN_WIDTH / 2
        # .loop

        # 	ld [hl], $ff

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # ; used for low level wild dungeon battles

        # LABEL: BattleTransition_HorizontalStripes
        self.C = 0xSCREEN_WIDT
        # 	hlcoord 0, 0

        # 	decoord 19, 1

        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # .loop

        # Stack operation: push bc
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push de
        # self.BattleTransition_HorizontalStripes_()
        # Stack operation: pop hl
        # self.BattleTransition_HorizontalStripes_()
        # self.BattleTransition_TransferDelay3()
        # Stack operation: pop de
        # Stack operation: pop hl
        # Stack operation: pop bc
        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Jump to BattleTransition_BlackScreen
        # 

        # LABEL: BattleTransition_HorizontalStripes_
        self.C = SCREEN_HEIGHT / 2
        self.DE = SCREEN_WIDTH * 2
        # .loop

        # 	ld [hl], $ff

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # ; used for high level wild non-dungeon battles

        # ; makes one full circle around the screen

        # ; by animating each half circle one at a time

        # LABEL: BattleTransition_Circle
        # self.BattleTransition_FlashScreen()
        # 	lb bc, 0, SCREEN_WIDTH / 2

        self.HL = BattleTransition_HalfCircle1
        # self.BattleTransition_Circle_Sub1()
        self.C = SCREEN_WIDTH / 2
        self.B = 1
        self.HL = BattleTransition_HalfCircle2
        # self.BattleTransition_Circle_Sub1()
        # Jump to BattleTransition_BlackScreen
        # 

        # LABEL: BattleTransition_FlashScreen
        self.B = 0x3
        # self.BattleTransition_FlashScreen_()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # LABEL: BattleTransition_Circle_Sub1
        # Stack operation: push bc
        # Stack operation: push hl
        self.A = self.B
        # self.BattleTransition_Circle_Sub2()
        # Stack operation: pop hl
        self.BC = 5
        self.HL = (self.HL + BC) & 0xFF
        # self.BattleTransition_TransferDelay3()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, BattleTransition_Circle_Sub1
        return
        # 

        # LABEL: BattleTransition_TransferDelay3
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # ; used for low level wild non-dungeon battles

        # ; makes two half circles around the screen

        # ; by animating both half circles at the same time

        # LABEL: BattleTransition_DoubleCircle
        # self.BattleTransition_FlashScreen()
        self.C = SCREEN_WIDTH / 2
        self.HL = BattleTransition_HalfCircle1
        self.DE = BattleTransition_HalfCircle2
        # .loop

        # Stack operation: push bc
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push de
        self.A = 0
        # self.BattleTransition_Circle_Sub2()
        # Stack operation: pop hl
        self.A = 0x1
        # self.BattleTransition_Circle_Sub2()
        # Stack operation: pop hl
        self.BC = 5
        self.HL = (self.HL + BC) & 0xFF
        self.E = self.L
        self.D = self.H
        # Stack operation: pop hl
        self.HL = (self.HL + BC) & 0xFF
        # self.BattleTransition_TransferDelay3()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Jump to BattleTransition_BlackScreen
        # 

        # LABEL: BattleTransition_Circle_Sub2
        # 	ld [wBattleTransitionCircleScreenQuadrantY], a

        self.A = [hli]
        # 	ld [wBattleTransitionCircleScreenQuadrantX], a

        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Jump to BattleTransition_Circle_Sub3
        # 

        # ; halves

        # 	const_def

        # 	const CIRCLE_LEFT

        # 	const CIRCLE_RIGHT

        # 

        # MACRO half_circle

        # 	; quadrant x, circle data, target coord

        # 	db \1

        # 	dw \2

        # 	dwcoord \3, \4

        # ENDM

        # 

        # LABEL: BattleTransition_HalfCircle1
        # 	half_circle CIRCLE_RIGHT, BattleTransition_CircleData1, 18,  6

        # 	half_circle CIRCLE_RIGHT, BattleTransition_CircleData2, 19,  3

        # 	half_circle CIRCLE_RIGHT, BattleTransition_CircleData3, 18,  0

        # 	half_circle CIRCLE_RIGHT, BattleTransition_CircleData4, 14,  0

        # 	half_circle CIRCLE_RIGHT, BattleTransition_CircleData5, 10,  0

        # 	half_circle CIRCLE_LEFT,  BattleTransition_CircleData5,  9,  0

        # 	half_circle CIRCLE_LEFT,  BattleTransition_CircleData4,  5,  0

        # 	half_circle CIRCLE_LEFT,  BattleTransition_CircleData3,  1,  0

        # 	half_circle CIRCLE_LEFT,  BattleTransition_CircleData2,  0,  3

        # 	half_circle CIRCLE_LEFT,  BattleTransition_CircleData1,  1,  6

        # 

        # LABEL: BattleTransition_HalfCircle2
        # 	half_circle CIRCLE_LEFT,  BattleTransition_CircleData1,  1, 11

        # 	half_circle CIRCLE_LEFT,  BattleTransition_CircleData2,  0, 14

        # 	half_circle CIRCLE_LEFT,  BattleTransition_CircleData3,  1, 17

        # 	half_circle CIRCLE_LEFT,  BattleTransition_CircleData4,  5, 17

        # 	half_circle CIRCLE_LEFT,  BattleTransition_CircleData5,  9, 17

        # 	half_circle CIRCLE_RIGHT, BattleTransition_CircleData5, 10, 17

        # 	half_circle CIRCLE_RIGHT, BattleTransition_CircleData4, 14, 17

        # 	half_circle CIRCLE_RIGHT, BattleTransition_CircleData3, 18, 17

        # 	half_circle CIRCLE_RIGHT, BattleTransition_CircleData2, 19, 14

        # 	half_circle CIRCLE_RIGHT, BattleTransition_CircleData1, 18, 11

        # 

        # LABEL: BattleTransition_Circle_Sub3
        # Stack operation: push hl
        self.A = [de]
        self.C = self.A
        self.DE = (self.DE + 1) & 0xFF
        # .loop1

        # 	ld [hl], $ff

        self.A = [wBattleTransitionCircleScreenQuadrantX]
        self.A = self.A & self.A
        # Jump to z, .skip1
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .skip2
        # .skip1

        self.HL = (self.HL - 1) & 0xFF
        # .skip2

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop1
        # Stack operation: pop hl
        self.A = [wBattleTransitionCircleScreenQuadrantY]
        self.A = self.A & self.A
        self.BC = 0xSCREEN_WIDT
        # Jump to z, .skip3
        self.BC = 0x-SCREEN_WIDT
        # .skip3

        self.HL = (self.HL + BC) & 0xFF
        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # Compare A with -1
        # 	ret z

        self.A = self.A & self.A
        # Jump to z, BattleTransition_Circle_Sub3
        self.C = self.A
        # .loop2

        self.A = [wBattleTransitionCircleScreenQuadrantX]
        self.A = self.A & self.A
        # Jump to z, .skip4
        self.HL = (self.HL - 1) & 0xFF
        # Jump to .skip5
        # .skip4

        self.HL = (self.HL + 1) & 0xFF
        # .skip5

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop2
        # Jump to BattleTransition_Circle_Sub3
        # 

        # BattleTransition_CircleData1: db 2, 3, 5, 4, 9, -1

        # BattleTransition_CircleData2: db 1, 1, 2, 2, 4, 2, 4, 2, 3, -1

        # BattleTransition_CircleData3: db 2, 1, 3, 1, 4, 1, 4, 1, 4, 1, 3, 1, 2, 1, 1, 1, 1, -1

        # BattleTransition_CircleData4: db 4, 1, 4, 0, 3, 1, 3, 0, 2, 1, 2, 0, 1, -1

        # BattleTransition_CircleData5: db 4, 0, 3, 0, 3, 0, 2, 0, 2, 0, 1, 0, 1, 0, 1, -1


