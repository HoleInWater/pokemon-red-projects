class Z80_engine_overworld_player_state:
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
        # ; only used for setting BIT_STANDING_ON_WARP of wMovementFlags upon entering a new map

        # LABEL: IsPlayerStandingOnWarp:
        self.A = [wNumberOfWarps]
        self.A = self.A & self.A
        # 	ret z

        self.C = self.A
        self.HL = wWarpEntries
        # .loop

        self.A = [wYCoord]
        # Compare A with [hl]
        # Jump to nz, .nextWarp1
        self.HL = (self.HL + 1) & 0xFF
        self.A = [wXCoord]
        # Compare A with [hl]
        # Jump to nz, .nextWarp2
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hli]  #  target warp
        # 	ld [wDestinationWarpID], a

        self.A = [hl]  #  target map
        # 	ldh [hWarpDestinationMap], a

        self.HL = wMovementFlags
        # 	set BIT_STANDING_ON_WARP, [hl]

        return
        # .nextWarp1

        self.HL = (self.HL + 1) & 0xFF
        # .nextWarp2

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: CheckForceBikeOrSurf:
        self.HL = wStatusFlags6
        # 	bit BIT_ALWAYS_ON_BIKE, [hl]

        # 	ret nz

        self.HL = ForcedBikeOrSurfMaps
        self.A = [wYCoord]
        self.B = self.A
        self.A = [wXCoord]
        self.C = self.A
        self.A = [wCurMap]
        self.D = self.A
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # 	ret z ; if we reach FF then it's not part of the list

        # Compare A with d  #  compare to current map
        # Jump to nz, .incorrectMap
        self.A = [hli]
        # Compare A with b  #  compare y-coord
        # Jump to nz, .incorrectY
        self.A = [hli]
        # Compare A with c  #  compare x-coord
        # Jump to nz, .loop  #  incorrect x-coord, check next item
        self.A = [wCurMap]
        # Compare A with SEAFOAM_ISLANDS_B3F
        self.A = SCRIPT_SEAFOAMISLANDSB3F_MOVE_OBJECT
        # 	ld [wSeafoamIslandsB3FCurScript], a

        # Jump to z, .forceSurfing
        self.A = [wCurMap]
        # Compare A with SEAFOAM_ISLANDS_B4F
        self.A = SCRIPT_SEAFOAMISLANDSB4F_MOVE_OBJECT
        # 	ld [wSeafoamIslandsB4FCurScript], a

        # Jump to z, .forceSurfing
        self.HL = wStatusFlags6
        # 	set BIT_ALWAYS_ON_BIKE, [hl]

        self.A = 0x1
        # 	ld [wWalkBikeSurfState], a

        # 	ld [wWalkBikeSurfStateCopy], a

        # Jump to ForceBikeOrSurf
        # .incorrectMap

        self.HL = (self.HL + 1) & 0xFF
        # .incorrectY

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .forceSurfing

        self.A = 0x2
        # 	ld [wWalkBikeSurfState], a

        # 	ld [wWalkBikeSurfStateCopy], a

        # Jump to ForceBikeOrSurf
        # 

        # INCLUDE "data/maps/force_bike_surf.asm"

        # 

        # LABEL: IsPlayerFacingEdgeOfMap:
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.A = [wSpritePlayerStateData1FacingDirection]
        # 	srl a

        self.C = self.A
        self.B = 0x0
        self.HL = .functionPointerTable
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.A = [wYCoord]
        self.B = self.A
        self.A = [wXCoord]
        self.C = self.A
        self.DE = .return
        # Stack operation: push de
        # Jump to hl
        # .return

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # .functionPointerTable

        # 	dw .facingDown

        # 	dw .facingUp

        # 	dw .facingLeft

        # 	dw .facingRight

        # 

        # .facingDown

        self.A = [wCurMapHeight]
        # 	add a

        self.A = (self.A - 1) & 0xFF
        # Compare A with b
        # Jump to z, .setCarry
        # Jump to .resetCarry
        # 

        # .facingUp

        self.A = self.B
        self.A = self.A & self.A
        # Jump to z, .setCarry
        # Jump to .resetCarry
        # 

        # .facingLeft

        self.A = self.C
        self.A = self.A & self.A
        # Jump to z, .setCarry
        # Jump to .resetCarry
        # 

        # .facingRight

        self.A = [wCurMapWidth]
        # 	add a

        self.A = (self.A - 1) & 0xFF
        # Compare A with c
        # Jump to z, .setCarry
        # Jump to .resetCarry
        # .resetCarry

        self.A = self.A & self.A
        return
        # .setCarry

        # 	scf

        return
        # 

        # LABEL: IsWarpTileInFrontOfPlayer:
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # self._GetTileAndCoordsInFrontOfPlayer()
        self.A = [wCurMap]
        # Compare A with SS_ANNE_BOW
        # Jump to z, IsSSAnneBowWarpTileInFrontOfPlayer
        self.A = [wSpritePlayerStateData1FacingDirection]
        # 	srl a

        self.C = self.A
        self.B = 0
        self.HL = WarpTileListPointers
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.A = [wTileInFrontOfPlayer]
        self.DE = 0x1
        # self.IsInArray()
        # .done

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # INCLUDE "data/tilesets/warp_carpet_tile_ids.asm"

        # 

        # LABEL: IsSSAnneBowWarpTileInFrontOfPlayer
        self.A = [wTileInFrontOfPlayer]
        # Compare A with $15
        # Jump to nz, .notSSAnne5Warp
        # 	scf

        # Jump to IsWarpTileInFrontOfPlayer.done
        # .notSSAnne5Warp

        self.A = self.A & self.A
        # Jump to IsWarpTileInFrontOfPlayer.done
        # 

        # LABEL: IsPlayerStandingOnDoorTileOrWarpTile:
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	farcall IsPlayerStandingOnDoorTile

        # Jump to c, .done
        self.A = [wCurMapTileset]
        # 	add a

        self.C = self.A
        self.B = 0x0
        self.HL = WarpTileIDPointers
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = 0x1
        # 	lda_coord 8, 9

        # self.IsInArray()
        # Jump to nc, .done
        self.HL = wMovementFlags
        # 	res BIT_STANDING_ON_WARP, [hl]

        # .done

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # INCLUDE "data/tilesets/warp_tile_ids.asm"

        # 

        # LABEL: PrintSafariZoneSteps:
        self.A = [wCurMap]
        # Compare A with SAFARI_ZONE_EAST
        # 	ret c

        # Compare A with CERULEAN_CAVE_2F
        # 	ret nc

        # 	hlcoord 0, 0

        self.B = 3
        self.C = 7
        # self.TextBoxBorder()
        # 	hlcoord 1, 1

        self.DE = wSafariSteps
        # 	lb bc, 2, 3

        # self.PrintNumber()
        # 	hlcoord 4, 1

        self.DE = SafariSteps
        # self.PlaceString()
        # 	hlcoord 1, 3

        self.DE = SafariBallText
        # self.PlaceString()
        self.A = [wNumSafariBalls]
        # Compare A with 10
        # Jump to nc, .tenOrMore
        # 	hlcoord 5, 3

        self.A = " "
        # 	ld [hl], a

        # .tenOrMore

        # 	hlcoord 6, 3

        self.DE = wNumSafariBalls
        # 	lb bc, 1, 2

        # Jump to PrintNumber
        # 

        # LABEL: SafariSteps
        # 	db "/500@"

        # 

        # LABEL: SafariBallText
        # 	db "BALL×× @"

        # 

        # LABEL: GetTileAndCoordsInFrontOfPlayer
        # self.GetPredefRegisters()
        # 

        # LABEL: _GetTileAndCoordsInFrontOfPlayer
        self.A = [wYCoord]
        self.D = self.A
        self.A = [wXCoord]
        self.E = self.A
        self.A = [wSpritePlayerStateData1FacingDirection]
        self.A = self.A & self.A  #  cp SPRITE_FACING_DOWN
        # Jump to nz, .notFacingDown
        # ; facing down

        # 	lda_coord 8, 11

        self.D = (self.D + 1) & 0xFF
        # Jump to .storeTile
        # .notFacingDown

        # Compare A with SPRITE_FACING_UP
        # Jump to nz, .notFacingUp
        # ; facing up

        # 	lda_coord 8, 7

        self.D = (self.D - 1) & 0xFF
        # Jump to .storeTile
        # .notFacingUp

        # Compare A with SPRITE_FACING_LEFT
        # Jump to nz, .notFacingLeft
        # ; facing left

        # 	lda_coord 6, 9

        self.E = (self.E - 1) & 0xFF
        # Jump to .storeTile
        # .notFacingLeft

        # Compare A with SPRITE_FACING_RIGHT
        # Jump to nz, .storeTile
        # ; facing right

        # 	lda_coord 10, 9

        self.E = (self.E + 1) & 0xFF
        # .storeTile

        self.C = self.A
        # 	ld [wTileInFrontOfPlayer], a

        return
        # 

        # ; hPlayerFacing

        # 	const_def

        # 	const BIT_FACING_DOWN  ; 0

        # 	const BIT_FACING_UP    ; 1

        # 	const BIT_FACING_LEFT  ; 2

        # 	const BIT_FACING_RIGHT ; 3

        # 

        # LABEL: GetTileTwoStepsInFrontOfPlayer
        self.A = 0
        # 	ldh [hPlayerFacing], a

        self.HL = wYCoord
        self.A = [hli]
        self.D = self.A
        self.E = [hl]
        self.A = [wSpritePlayerStateData1FacingDirection]
        self.A = self.A & self.A  #  cp SPRITE_FACING_DOWN
        # Jump to nz, .notFacingDown
        # ; facing down

        self.HL = hPlayerFacing
        # 	set BIT_FACING_DOWN, [hl]

        # 	lda_coord 8, 13

        self.D = (self.D + 1) & 0xFF
        # Jump to .storeTile
        # .notFacingDown

        # Compare A with SPRITE_FACING_UP
        # Jump to nz, .notFacingUp
        # ; facing up

        self.HL = hPlayerFacing
        # 	set BIT_FACING_UP, [hl]

        # 	lda_coord 8, 5

        self.D = (self.D - 1) & 0xFF
        # Jump to .storeTile
        # .notFacingUp

        # Compare A with SPRITE_FACING_LEFT
        # Jump to nz, .notFacingLeft
        # ; facing left

        self.HL = hPlayerFacing
        # 	set BIT_FACING_LEFT, [hl]

        # 	lda_coord 4, 9

        self.E = (self.E - 1) & 0xFF
        # Jump to .storeTile
        # .notFacingLeft

        # Compare A with SPRITE_FACING_RIGHT
        # Jump to nz, .storeTile
        # ; facing right

        self.HL = hPlayerFacing
        # 	set BIT_FACING_RIGHT, [hl]

        # 	lda_coord 12, 9

        self.E = (self.E + 1) & 0xFF
        # .storeTile

        self.C = self.A
        # 	ld [wTileInFrontOfBoulderAndBoulderCollisionResult], a

        # 	ld [wTileInFrontOfPlayer], a

        return
        # 

        # LABEL: CheckForCollisionWhenPushingBoulder
        # self.GetTileTwoStepsInFrontOfPlayer()
        self.HL = wTilesetCollisionPtr
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .done  #  if the tile two steps ahead is not passable
        # Compare A with c
        # Jump to nz, .loop
        self.HL = TilePairCollisionsLand
        # self.CheckForTilePairCollisions2()
        self.A = 0xff
        # Jump to c, .done  #  if there is an elevation difference between the current tile and the one two steps ahead
        self.A = [wTileInFrontOfBoulderAndBoulderCollisionResult]
        # Compare A with $15  #  stairs tile
        self.A = 0xff
        # Jump to z, .done  #  if the tile two steps ahead is stairs
        # self.CheckForBoulderCollisionWithSprites()
        # .done

        # 	ld [wTileInFrontOfBoulderAndBoulderCollisionResult], a

        return
        # 

        # ; sets a to $ff if there is a collision and $00 if there is no collision

        # LABEL: CheckForBoulderCollisionWithSprites
        self.A = [wBoulderSpriteIndex]
        self.A = (self.A - 1) & 0xFF
        # 	swap a

        self.D = 0
        self.E = self.A
        self.HL = wSprite01StateData2MapY
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]  #  map Y position
        # 	ldh [hPlayerYCoord], a

        self.A = [hl]  #  map X position
        # 	ldh [hPlayerXCoord], a

        self.A = [wNumSprites]
        self.C = self.A
        self.DE = 0xf
        self.HL = wSprite01StateData2MapY
        # 	ldh a, [hPlayerFacing]

        self.A = self.A & (1 << BIT_FACING_UP) | (1 << BIT_FACING_DOWN)
        # Jump to z, .pushingHorizontallyLoop
        # .pushingVerticallyLoop

        self.HL = (self.HL + 1) & 0xFF
        # 	ldh a, [hPlayerXCoord]

        # Compare A with [hl]
        # Jump to nz, .nextSprite1  #  if X coordinates don't match
        self.HL = (self.HL - 1) & 0xFF
        self.A = [hli]
        self.B = self.A
        # 	ldh a, [hPlayerFacing]

        # 	ASSERT BIT_FACING_DOWN == 0

        # 	rrca

        # Jump to c, .pushingDown
        # ; pushing up

        # 	ldh a, [hPlayerYCoord]

        self.A = (self.A - 1) & 0xFF
        # Jump to .compareYCoords
        # .pushingDown

        # 	ldh a, [hPlayerYCoord]

        self.A = (self.A + 1) & 0xFF
        # .compareYCoords

        # Compare A with b
        # Jump to z, .failure
        # .nextSprite1

        self.C = (self.C - 1) & 0xFF
        # Jump to z, .success
        self.HL = (self.HL + DE) & 0xFF
        # Jump to .pushingVerticallyLoop
        # .pushingHorizontallyLoop

        self.A = [hli]
        self.B = self.A
        # 	ldh a, [hPlayerYCoord]

        # Compare A with b
        # Jump to nz, .nextSprite2
        self.B = [hl]
        # 	ldh a, [hPlayerFacing]

        # 	bit BIT_FACING_LEFT, a

        # Jump to nz, .pushingLeft
        # ; pushing right

        # 	ldh a, [hPlayerXCoord]

        self.A = (self.A + 1) & 0xFF
        # Jump to .compareXCoords
        # .pushingLeft

        # 	ldh a, [hPlayerXCoord]

        self.A = (self.A - 1) & 0xFF
        # .compareXCoords

        # Compare A with b
        # Jump to z, .failure
        # .nextSprite2

        self.C = (self.C - 1) & 0xFF
        # Jump to z, .success
        self.HL = (self.HL + DE) & 0xFF
        # Jump to .pushingHorizontallyLoop
        # .failure

        self.A = 0xff
        return
        # .success

        self.A = 0
        return

