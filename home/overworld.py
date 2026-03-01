class Z80_home_overworld:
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
        # LABEL: HandleMidJump:
        # ; Handle the player jumping down

        # ; a ledge in the overworld.

        # 	farjp _HandleMidJump

        # 

        # LABEL: EnterMap:
        # ; Load a new map.

        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # self.LoadMapData()
        # 	farcall ClearVariablesOnEnterMap

        self.HL = wStatusFlags2
        # 	bit BIT_WILD_ENCOUNTER_COOLDOWN, [hl]

        # Jump to z, .skipGivingThreeStepsOfNoRandomBattles
        self.A = 3  #  minimum number of steps between battles
        # 	ld [wNumberOfNoRandomBattleStepsLeft], a

        # .skipGivingThreeStepsOfNoRandomBattles

        self.HL = wStatusFlags4
        # 	bit BIT_BATTLE_OVER_OR_BLACKOUT, [hl]

        # 	res BIT_BATTLE_OVER_OR_BLACKOUT, [hl]

        # self.z, ResetUsingStrengthOutOfBattleBit()
        # self.nz, MapEntryAfterBattle()
        self.HL = wStatusFlags6
        self.A = [hl]
        self.A = self.A & (1 << BIT_FLY_WARP) | (1 << BIT_DUNGEON_WARP)
        # Jump to z, .didNotEnterUsingFlyWarpOrDungeonWarp
        # 	res BIT_FLY_WARP, [hl]

        # 	farcall EnterMapAnim

        # self.UpdateSprites()
        # .didNotEnterUsingFlyWarpOrDungeonWarp

        # 	farcall CheckForceBikeOrSurf ; handle currents in SF islands and forced bike riding in cycling road

        self.HL = wStatusFlags3
        # 	res BIT_NO_NPC_FACE_PLAYER, [hl]

        # self.UpdateSprites()
        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        # 	set BIT_CUR_MAP_LOADED_2, [hl]

        self.A = 0
        # 	ld [wJoyIgnore], a

        # 

        # LABEL: OverworldLoop:
        # self.DelayFrame()
        # LABEL: OverworldLoopLessDelay:
        # self.DelayFrame()
        # self.LoadGBPal()
        self.A = [wMovementFlags]
        # 	bit BIT_LEDGE_OR_FISHING, a

        # self.nz, HandleMidJump()
        self.A = [wWalkCounter]
        self.A = self.A & self.A
        # Jump to nz, .moveAhead  #  if the player sprite has not yet completed the walking animation
        # self.JoypadOverworld()  #  get joypad state (which is possibly simulated)
        # 	farcall SafariZoneCheck

        self.A = [wSafariZoneGameOver]
        self.A = self.A & self.A
        # Jump to nz, WarpFound2
        self.HL = wStatusFlags3
        # 	bit BIT_WARP_FROM_CUR_SCRIPT, [hl]

        # 	res BIT_WARP_FROM_CUR_SCRIPT, [hl]

        # Jump to nz, WarpFound2
        self.A = [wStatusFlags6]
        self.A = self.A & (1 << BIT_FLY_WARP) | (1 << BIT_DUNGEON_WARP)
        # Jump to nz, HandleFlyWarpOrDungeonWarp
        self.A = [wCurOpponent]
        self.A = self.A & self.A
        # Jump to nz, .newBattle
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_MOVEMENT_STATE, a

        # Jump to z, .notSimulating
        # 	ldh a, [hJoyHeld]

        # Jump to .checkIfStartIsPressed
        # .notSimulating

        # 	ldh a, [hJoyPressed]

        # .checkIfStartIsPressed

        # 	bit B_PAD_START, a

        # Jump to z, .startButtonNotPressed
        # ; if START is pressed

        self.A = 0  #  TEXT_START_MENU
        # 	ldh [hTextID], a

        # Jump to .displayDialogue
        # .startButtonNotPressed

        # 	bit B_PAD_A, a

        # Jump to z, .checkIfDownButtonIsPressed
        # ; if A is pressed

        self.A = [wStatusFlags5]
        # 	bit BIT_UNKNOWN_5_2, a

        # Jump to nz, .noDirectionButtonsPressed
        # self.IsPlayerCharacterBeingControlledByGame()
        # Jump to nz, .checkForOpponent
        # self.CheckForHiddenObjectOrBookshelfOrCardKeyDoor()
        # 	ldh a, [hItemAlreadyFound]

        self.A = self.A & self.A
        # Jump to z, OverworldLoop  #  jump if a hidden object or bookshelf was found, but not if a card key door was found
        # self.IsSpriteOrSignInFrontOfPlayer()
        # 	ldh a, [hTextID]

        self.A = self.A & self.A
        # Jump to z, OverworldLoop
        # .displayDialogue

        # 	predef GetTileAndCoordsInFrontOfPlayer

        # self.UpdateSprites()
        self.A = [wMiscFlags]
        # 	bit BIT_TURNING, a

        # Jump to nz, .checkForOpponent
        # 	bit BIT_SEEN_BY_TRAINER, a

        # Jump to nz, .checkForOpponent
        # 	lda_coord 8, 9

        # 	ld [wTilePlayerStandingOn], a ; checked when using Surf for forbidden tile pairs

        # self.DisplayTextID()  #  display either the start menu or the NPC/sign text
        self.A = [wEnteringCableClub]
        self.A = self.A & self.A
        # Jump to z, .checkForOpponent
        self.A = (self.A - 1) & 0xFF
        self.A = 0
        # 	ld [wEnteringCableClub], a

        # Jump to z, .changeMap
        # ; XXX can this code be reached?

        # 	predef TryLoadSaveFile

        self.A = [wCurMap]
        # 	ld [wDestinationMap], a

        # self.PrepareForSpecialWarp()
        self.A = [wCurMap]
        # self.SwitchToMapRomBank()  #  switch to the ROM bank of the current map
        self.HL = wCurMapTileset
        # 	set BIT_NO_PREVIOUS_MAP, [hl]

        # .changeMap

        # Jump to EnterMap
        # .checkForOpponent

        self.A = [wCurOpponent]
        self.A = self.A & self.A
        # Jump to nz, .newBattle
        # Jump to OverworldLoop
        # .noDirectionButtonsPressed

        self.HL = wMiscFlags
        # 	res BIT_TURNING, [hl]

        # self.UpdateSprites()
        self.A = 1
        # 	ld [wCheckFor180DegreeTurn], a

        self.A = [wPlayerMovingDirection]  #  the direction that was pressed last time
        self.A = self.A & self.A
        # Jump to z, OverworldLoop
        # ; if a direction was pressed last time

        # 	ld [wPlayerLastStopDirection], a ; save the last direction

        self.A = 0
        # 	ld [wPlayerMovingDirection], a ; zero the direction

        # Jump to OverworldLoop
        # 

        # .checkIfDownButtonIsPressed

        # 	ldh a, [hJoyHeld] ; current joypad state

        # 	bit B_PAD_DOWN, a

        # Jump to z, .checkIfUpButtonIsPressed
        self.A = 1
        # 	ld [wSpritePlayerStateData1YStepVector], a

        self.A = PLAYER_DIR_DOWN
        # Jump to .handleDirectionButtonPress
        # 

        # .checkIfUpButtonIsPressed

        # 	bit B_PAD_UP, a

        # Jump to z, .checkIfLeftButtonIsPressed
        self.A = -1
        # 	ld [wSpritePlayerStateData1YStepVector], a

        self.A = PLAYER_DIR_UP
        # Jump to .handleDirectionButtonPress
        # 

        # .checkIfLeftButtonIsPressed

        # 	bit B_PAD_LEFT, a

        # Jump to z, .checkIfRightButtonIsPressed
        self.A = -1
        # 	ld [wSpritePlayerStateData1XStepVector], a

        self.A = PLAYER_DIR_LEFT
        # Jump to .handleDirectionButtonPress
        # 

        # .checkIfRightButtonIsPressed

        # 	bit B_PAD_RIGHT, a

        # Jump to z, .noDirectionButtonsPressed
        self.A = 1
        # 	ld [wSpritePlayerStateData1XStepVector], a

        # 

        # 

        # .handleDirectionButtonPress

        # 	ld [wPlayerDirection], a ; new direction

        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_MOVEMENT_STATE, a

        # Jump to nz, .noDirectionChange  #  ignore direction changes if we are
        self.A = [wCheckFor180DegreeTurn]
        self.A = self.A & self.A
        # Jump to z, .noDirectionChange
        self.A = [wPlayerDirection]  #  new direction
        self.B = self.A
        self.A = [wPlayerLastStopDirection]  #  old direction
        # Compare A with b
        # Jump to z, .noDirectionChange
        # ; Check whether the player did a 180-degree turn.

        # ; It appears that this code was supposed to show the player rotate by having

        # ; the player's sprite face an intermediate direction before facing the opposite

        # ; direction (instead of doing an instantaneous about-face), but the intermediate

        # ; direction is only set for a short period of time. It is unlikely for it to

        # ; ever be visible because DelayFrame is called at the start of OverworldLoop and

        # ; normally not enough cycles would be executed between then and the time the

        # ; direction is set for V-blank to occur while the direction is still set.

        # 	swap a ; put old direction in upper half

        self.A = self.A | self.B  #  put new direction in lower half
        # Compare A with (PLAYER_DIR_DOWN << 4) | PLAYER_DIR_UP  #  change dir from down to up
        # Jump to nz, .notDownToUp
        self.A = PLAYER_DIR_LEFT
        # 	ld [wPlayerMovingDirection], a

        # Jump to .holdIntermediateDirectionLoop
        # .notDownToUp

        # Compare A with (PLAYER_DIR_UP << 4) | PLAYER_DIR_DOWN  #  change dir from up to down
        # Jump to nz, .notUpToDown
        self.A = PLAYER_DIR_RIGHT
        # 	ld [wPlayerMovingDirection], a

        # Jump to .holdIntermediateDirectionLoop
        # .notUpToDown

        # Compare A with (PLAYER_DIR_RIGHT << 4) | PLAYER_DIR_LEFT  #  change dir from right to left
        # Jump to nz, .notRightToLeft
        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerMovingDirection], a

        # Jump to .holdIntermediateDirectionLoop
        # .notRightToLeft

        # Compare A with (PLAYER_DIR_LEFT << 4) | PLAYER_DIR_RIGHT  #  change dir from left to right
        # Jump to nz, .holdIntermediateDirectionLoop
        self.A = PLAYER_DIR_UP
        # 	ld [wPlayerMovingDirection], a

        # .holdIntermediateDirectionLoop

        self.HL = wMiscFlags
        # 	set BIT_TURNING, [hl]

        self.HL = wCheckFor180DegreeTurn
        # 	dec [hl]

        # Jump to nz, .holdIntermediateDirectionLoop
        self.A = [wPlayerDirection]
        # 	ld [wPlayerMovingDirection], a

        # self.NewBattle()
        # Jump to c, .battleOccurred
        # Jump to OverworldLoop
        # 

        # .noDirectionChange

        self.A = [wPlayerDirection]  #  current direction
        # 	ld [wPlayerMovingDirection], a ; save direction

        # self.UpdateSprites()
        self.A = [wWalkBikeSurfState]
        # Compare A with $02  #  surfing
        # Jump to z, .surfing
        # ; not surfing

        # self.CollisionCheckOnLand()
        # Jump to nc, .noCollision
        # ; collision occurred

        # Stack operation: push hl
        self.HL = wMovementFlags
        # 	bit BIT_STANDING_ON_WARP, [hl]

        # Stack operation: pop hl
        # Jump to z, OverworldLoop
        # ; collision occurred while standing on a warp

        # Stack operation: push hl
        # self.ExtraWarpCheck()  #  sets carry if there is a potential to warp
        # Stack operation: pop hl
        # Jump to c, CheckWarpsCollision
        # Jump to OverworldLoop
        # 

        # .surfing

        # self.CollisionCheckOnWater()
        # Jump to c, OverworldLoop
        # 

        # .noCollision

        self.A = 0x08
        # 	ld [wWalkCounter], a

        # Jump to .moveAhead2
        # 

        # .moveAhead

        self.A = [wMovementFlags]
        # 	bit BIT_SPINNING, a

        # Jump to z, .noSpinning
        # 	farcall LoadSpinnerArrowTiles

        # .noSpinning

        # self.UpdateSprites()
        # 

        # .moveAhead2

        self.HL = wMiscFlags
        # 	res BIT_TURNING, [hl]

        self.A = [wWalkBikeSurfState]
        self.A = (self.A - 1) & 0xFF  #  riding a bike?
        # Jump to nz, .normalPlayerSpriteAdvancement
        self.A = [wMovementFlags]
        # 	bit BIT_LEDGE_OR_FISHING, a

        # Jump to nz, .normalPlayerSpriteAdvancement
        # self.DoBikeSpeedup()
        # .normalPlayerSpriteAdvancement

        # self.AdvancePlayerSprite()
        self.A = [wWalkCounter]
        self.A = self.A & self.A
        # Jump to nz, CheckMapConnections  #  it seems like this check will never succeed (the other place where CheckMapConnections is run works)
        # ; walking animation finished

        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_MOVEMENT_STATE, a

        # Jump to nz, .doneStepCounting  #  if button presses are being simulated, don't count steps
        # ; step counting

        self.HL = wStepCounter
        # 	dec [hl]

        self.A = [wStatusFlags2]
        # 	bit BIT_WILD_ENCOUNTER_COOLDOWN, a

        # Jump to z, .doneStepCounting
        self.HL = wNumberOfNoRandomBattleStepsLeft
        # 	dec [hl]

        # Jump to nz, .doneStepCounting
        self.HL = wStatusFlags2
        # 	res BIT_WILD_ENCOUNTER_COOLDOWN, [hl]

        # .doneStepCounting

        # 	CheckEvent EVENT_IN_SAFARI_ZONE

        # Jump to z, .notSafariZone
        # 	farcall SafariZoneCheckSteps

        self.A = [wSafariZoneGameOver]
        self.A = self.A & self.A
        # Jump to nz, WarpFound2
        # .notSafariZone

        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # Jump to nz, CheckWarpsNoCollision
        # 	predef ApplyOutOfBattlePoisonDamage ; also increment daycare mon exp

        self.A = [wOutOfBattleBlackout]
        self.A = self.A & self.A
        # Jump to nz, HandleBlackOut  #  if all pokemon fainted
        # .newBattle

        # self.NewBattle()
        self.HL = wMovementFlags
        # 	res BIT_STANDING_ON_WARP, [hl]

        # Jump to nc, CheckWarpsNoCollision  #  check for warps if there was no battle
        # .battleOccurred

        self.HL = wStatusFlags3
        # 	res BIT_TALKED_TO_TRAINER, [hl]

        self.HL = wStatusFlags7
        # 	res BIT_TRAINER_BATTLE, [hl]

        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        # 	set BIT_CUR_MAP_LOADED_2, [hl]

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = [wCurMap]
        # Compare A with CINNABAR_GYM
        # Jump to nz, .notCinnabarGym
        # 	SetEvent EVENT_2A7

        # .notCinnabarGym

        self.HL = wStatusFlags4
        # 	set BIT_BATTLE_OVER_OR_BLACKOUT, [hl]

        self.A = [wCurMap]
        # Compare A with OAKS_LAB
        # Jump to z, .noFaintCheck  #  no blacking out if the player lost to the rival in Oak's lab
        # 	callfar AnyPartyAlive

        self.A = self.D
        self.A = self.A & self.A
        # Jump to z, .allPokemonFainted
        # .noFaintCheck

        self.C = 10
        # self.DelayFrames()
        # Jump to EnterMap
        # .allPokemonFainted

        self.A = 0xff
        # 	ld [wIsInBattle], a

        # self.RunMapScript()
        # Jump to HandleBlackOut
        # 

        # ; function to determine if there will be a battle and execute it (either a trainer battle or wild battle)

        # ; sets carry if a battle occurred and unsets carry if not

        # LABEL: NewBattle:
        self.A = [wStatusFlags3]
        # 	bit BIT_ON_DUNGEON_WARP, a

        # Jump to nz, .noBattle
        # self.IsPlayerCharacterBeingControlledByGame()
        # Jump to nz, .noBattle  #  no battle if the player character is under the game's control
        self.A = [wStatusFlags4]
        # 	bit BIT_NO_BATTLES, a

        # Jump to nz, .noBattle
        # 	farjp InitBattle

        # .noBattle

        self.A = self.A & self.A
        return
        # 

        # ; function to make bikes twice as fast as walking

        # LABEL: DoBikeSpeedup:
        self.A = [wNPCMovementScriptPointerTableNum]
        self.A = self.A & self.A
        # 	ret nz

        self.A = [wCurMap]
        # Compare A with ROUTE_17  #  Cycling Road
        # Jump to nz, .goFaster
        # 	ldh a, [hJoyHeld]

        self.A = self.A & PAD_UP | PAD_LEFT | PAD_RIGHT
        # 	ret nz

        # .goFaster

        # Jump to AdvancePlayerSprite
        # 

        # ; check if the player has stepped onto a warp after having not collided

        # LABEL: CheckWarpsNoCollision:
        self.A = [wNumberOfWarps]
        self.A = self.A & self.A
        # Jump to z, CheckMapConnections
        self.A = [wNumberOfWarps]
        self.B = 0
        self.C = self.A
        self.A = [wYCoord]
        self.D = self.A
        self.A = [wXCoord]
        self.E = self.A
        self.HL = wWarpEntries
        # LABEL: CheckWarpsNoCollisionLoop:
        self.A = [hli]  #  check if the warp's Y position matches
        # Compare A with d
        # Jump to nz, CheckWarpsNoCollisionRetry1
        self.A = [hli]  #  check if the warp's X position matches
        # Compare A with e
        # Jump to nz, CheckWarpsNoCollisionRetry2
        # ; if a match was found

        # Stack operation: push hl
        # Stack operation: push bc
        self.HL = wMovementFlags
        # 	set BIT_STANDING_ON_WARP, [hl]

        # 	farcall IsPlayerStandingOnDoorTileOrWarpTile

        # Stack operation: pop bc
        # Stack operation: pop hl
        # Jump to c, WarpFound1  #  jump if standing on door or warp
        # Stack operation: push hl
        # Stack operation: push bc
        # self.ExtraWarpCheck()
        # Stack operation: pop bc
        # Stack operation: pop hl
        # Jump to nc, CheckWarpsNoCollisionRetry2
        # ; if the extra check passed

        self.A = [wStatusFlags7]
        # 	bit BIT_FORCED_WARP, a

        # Jump to nz, WarpFound1
        # Stack operation: push de
        # Stack operation: push bc
        # self.Joypad()
        # Stack operation: pop bc
        # Stack operation: pop de
        # 	ldh a, [hJoyHeld]

        self.A = self.A & PAD_CTRL_PAD
        # Jump to z, CheckWarpsNoCollisionRetry2  #  if directional buttons aren't being pressed, do not pass through the warp
        # Jump to WarpFound1
        # 

        # ; check if the player has stepped onto a warp after having collided

        # LABEL: CheckWarpsCollision:
        self.A = [wNumberOfWarps]
        self.C = self.A
        self.HL = wWarpEntries
        # .loop

        self.A = [hli]  #  Y coordinate of warp
        self.B = self.A
        self.A = [wYCoord]
        # Compare A with b
        # Jump to nz, .retry1
        self.A = [hli]  #  X coordinate of warp
        self.B = self.A
        self.A = [wXCoord]
        # Compare A with b
        # Jump to nz, .retry2
        self.A = [hli]
        # 	ld [wDestinationWarpID], a

        self.A = [hl]
        # 	ldh [hWarpDestinationMap], a

        # Jump to WarpFound2
        # .retry1

        self.HL = (self.HL + 1) & 0xFF
        # .retry2

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # Jump to OverworldLoop
        # 

        # LABEL: CheckWarpsNoCollisionRetry1:
        self.HL = (self.HL + 1) & 0xFF
        # LABEL: CheckWarpsNoCollisionRetry2:
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to ContinueCheckWarpsNoCollisionLoop
        # 

        # LABEL: WarpFound1:
        self.A = [hli]
        # 	ld [wDestinationWarpID], a

        self.A = [hli]
        # 	ldh [hWarpDestinationMap], a

        # 

        # LABEL: WarpFound2:
        self.A = [wNumberOfWarps]
        self.A = (self.A - self.C) & 0xFF
        # 	ld [wWarpedFromWhichWarp], a ; save ID of used warp

        self.A = [wCurMap]
        # 	ld [wWarpedFromWhichMap], a

        # self.CheckIfInOutsideMap()
        # Jump to nz, .indoorMaps
        # ; this is for handling "outside" maps that can't have the 0xFF destination map

        self.A = [wCurMap]
        # 	ld [wLastMap], a

        self.A = [wCurMapWidth]
        # 	ld [wUnusedLastMapWidth], a

        # 	ldh a, [hWarpDestinationMap]

        # 	ld [wCurMap], a

        # Compare A with ROCK_TUNNEL_1F
        # Jump to nz, .notRockTunnel
        self.A = 0x06
        # 	ld [wMapPalOffset], a

        # self.GBFadeOutToBlack()
        # .notRockTunnel

        # self.PlayMapChangeSound()
        # Jump to .done
        # 

        # ; for maps that can have the 0xFF destination map, which means to return to the outside map

        # ; not all these maps are necessarily indoors, though

        # .indoorMaps

        # 	ldh a, [hWarpDestinationMap] ; destination map

        # Compare A with LAST_MAP
        # Jump to z, .goBackOutside
        # ; if not going back to the previous map

        # 	ld [wCurMap], a

        # 	farcall IsPlayerStandingOnWarpPadOrHole

        self.A = [wStandingOnWarpPadOrHole]
        self.A = (self.A - 1) & 0xFF  #  is the player on a warp pad?
        # Jump to nz, .notWarpPad
        # ; if the player is on a warp pad

        self.HL = wStatusFlags6
        # 	set BIT_FLY_WARP, [hl]

        # self.LeaveMapAnim()
        # Jump to .skipMapChangeSound
        # .notWarpPad

        # self.PlayMapChangeSound()
        # .skipMapChangeSound

        self.HL = wMovementFlags
        # 	res BIT_STANDING_ON_DOOR, [hl]

        # 	res BIT_EXITING_DOOR, [hl]

        # Jump to .done
        # .goBackOutside

        self.A = [wLastMap]
        # 	ld [wCurMap], a

        # self.PlayMapChangeSound()
        self.A = 0
        # 	ld [wMapPalOffset], a

        # .done

        self.HL = wMovementFlags
        # 	set BIT_STANDING_ON_DOOR, [hl] ; have the player's sprite step out from the door (if there is one)

        # self.IgnoreInputForHalfSecond()
        # Jump to EnterMap
        # 

        # LABEL: ContinueCheckWarpsNoCollisionLoop:
        self.B = (self.B + 1) & 0xFF  #  increment warp number
        self.C = (self.C - 1) & 0xFF  #  decrement number of warps
        # Jump to nz, CheckWarpsNoCollisionLoop
        # 

        # ; if no matching warp was found

        # LABEL: CheckMapConnections:
        # .checkWestMap

        self.A = [wXCoord]
        # Compare A with $ff
        # Jump to nz, .checkEastMap
        self.A = [wWestConnectedMap]
        # 	ld [wCurMap], a

        self.A = [wWestConnectedMapXAlignment]  #  new X coordinate upon entering west map
        # 	ld [wXCoord], a

        self.A = [wYCoord]
        self.C = self.A
        self.A = [wWestConnectedMapYAlignment]  #  Y adjustment upon entering west map
        # 	add c

        self.C = self.A
        # 	ld [wYCoord], a

        self.A = [wWestConnectedMapViewPointer]  #  pointer to upper left corner of map without adjustment for Y position
        self.L = self.A
        self.A = [wWestConnectedMapViewPointer + 1]
        self.H = self.A
        # 	srl c

        # Jump to z, .savePointer1
        # .pointerAdjustmentLoop1

        self.A = [wWestConnectedMapWidth]  #  width of connected map
        # 	add MAP_BORDER * 2

        self.E = self.A
        self.D = 0
        self.B = 0
        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .pointerAdjustmentLoop1
        # .savePointer1

        self.A = self.L
        # 	ld [wCurrentTileBlockMapViewPointer], a ; pointer to upper left corner of current tile block map section

        self.A = self.H
        # 	ld [wCurrentTileBlockMapViewPointer + 1], a

        # Jump to .loadNewMap
        # 

        # .checkEastMap

        self.B = self.A
        self.A = [wCurrentMapWidth2]  #  map width
        # Compare A with b
        # Jump to nz, .checkNorthMap
        self.A = [wEastConnectedMap]
        # 	ld [wCurMap], a

        self.A = [wEastConnectedMapXAlignment]  #  new X coordinate upon entering east map
        # 	ld [wXCoord], a

        self.A = [wYCoord]
        self.C = self.A
        self.A = [wEastConnectedMapYAlignment]  #  Y adjustment upon entering east map
        # 	add c

        self.C = self.A
        # 	ld [wYCoord], a

        self.A = [wEastConnectedMapViewPointer]  #  pointer to upper left corner of map without adjustment for Y position
        self.L = self.A
        self.A = [wEastConnectedMapViewPointer + 1]
        self.H = self.A
        # 	srl c

        # Jump to z, .savePointer2
        # .pointerAdjustmentLoop2

        self.A = [wEastConnectedMapWidth]
        # 	add MAP_BORDER * 2

        self.E = self.A
        self.D = 0
        self.B = 0
        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .pointerAdjustmentLoop2
        # .savePointer2

        self.A = self.L
        # 	ld [wCurrentTileBlockMapViewPointer], a ; pointer to upper left corner of current tile block map section

        self.A = self.H
        # 	ld [wCurrentTileBlockMapViewPointer + 1], a

        # Jump to .loadNewMap
        # 

        # .checkNorthMap

        self.A = [wYCoord]
        # Compare A with $ff
        # Jump to nz, .checkSouthMap
        self.A = [wNorthConnectedMap]
        # 	ld [wCurMap], a

        self.A = [wNorthConnectedMapYAlignment]  #  new Y coordinate upon entering north map
        # 	ld [wYCoord], a

        self.A = [wXCoord]
        self.C = self.A
        self.A = [wNorthConnectedMapXAlignment]  #  X adjustment upon entering north map
        # 	add c

        self.C = self.A
        # 	ld [wXCoord], a

        self.A = [wNorthConnectedMapViewPointer]  #  pointer to upper left corner of map without adjustment for X position
        self.L = self.A
        self.A = [wNorthConnectedMapViewPointer + 1]
        self.H = self.A
        self.B = 0
        # 	srl c

        self.HL = (self.HL + BC) & 0xFF
        self.A = self.L
        # 	ld [wCurrentTileBlockMapViewPointer], a ; pointer to upper left corner of current tile block map section

        self.A = self.H
        # 	ld [wCurrentTileBlockMapViewPointer + 1], a

        # Jump to .loadNewMap
        # 

        # .checkSouthMap

        self.B = self.A
        self.A = [wCurrentMapHeight2]
        # Compare A with b
        # Jump to nz, .didNotEnterConnectedMap
        self.A = [wSouthConnectedMap]
        # 	ld [wCurMap], a

        self.A = [wSouthConnectedMapYAlignment]  #  new Y coordinate upon entering south map
        # 	ld [wYCoord], a

        self.A = [wXCoord]
        self.C = self.A
        self.A = [wSouthConnectedMapXAlignment]  #  X adjustment upon entering south map
        # 	add c

        self.C = self.A
        # 	ld [wXCoord], a

        self.A = [wSouthConnectedMapViewPointer]  #  pointer to upper left corner of map without adjustment for X position
        self.L = self.A
        self.A = [wSouthConnectedMapViewPointer + 1]
        self.H = self.A
        self.B = 0
        # 	srl c

        self.HL = (self.HL + BC) & 0xFF
        self.A = self.L
        # 	ld [wCurrentTileBlockMapViewPointer], a ; pointer to upper left corner of current tile block map section

        self.A = self.H
        # 	ld [wCurrentTileBlockMapViewPointer + 1], a

        # .loadNewMap ; load the connected map that was entered

        # self.LoadMapHeader()
        # self.PlayDefaultMusicFadeOutCurrent()
        self.B = SET_PAL_OVERWORLD
        # self.RunPaletteCommand()
        # ; Since the sprite set shouldn't change, this will just update VRAM slots at

        # ; x#SPRITESTATEDATA2_IMAGEBASEOFFSET without loading any tile patterns.

        # 	farcall InitMapSprites

        # self.LoadTileBlockMap()
        # Jump to OverworldLoopLessDelay
        # 

        # .didNotEnterConnectedMap

        # Jump to OverworldLoop
        # 

        # ; function to play a sound when changing maps

        # LABEL: PlayMapChangeSound:
        # 	lda_coord 8, 8 ; upper left tile of the 4x4 square the player's sprite is standing on

        # Compare A with $0b  #  door tile in tileset 0
        # Jump to nz, .didNotGoThroughDoor
        self.A = SFX_GO_INSIDE
        # Jump to .playSound
        # .didNotGoThroughDoor

        self.A = SFX_GO_OUTSIDE
        # .playSound

        # self.PlaySound()
        self.A = [wMapPalOffset]
        self.A = self.A & self.A
        # 	ret nz

        # Jump to GBFadeOutToBlack
        # 

        # LABEL: CheckIfInOutsideMap:
        # ; If the player is in an outside map (a town or route), set the z flag

        self.A = [wCurMapTileset]
        self.A = self.A & self.A  #  most towns/routes have tileset 0 (OVERWORLD)
        # 	ret z

        # Compare A with PLATEAU  #  Route 23 / Indigo Plateau
        return
        # 

        # ; this function is an extra check that sometimes has to pass in order to warp, beyond just standing on a warp

        # ; the "sometimes" qualification is necessary because of CheckWarpsNoCollision's behavior

        # ; depending on the map, either "function 1" or "function 2" is used for the check

        # ; "function 1" passes when the player is at the edge of the map and is facing towards the outside of the map

        # ; "function 2" passes when the the tile in front of the player is among a certain set

        # ; sets carry if the check passes, otherwise clears carry

        # LABEL: ExtraWarpCheck:
        self.A = [wCurMap]
        # Compare A with SS_ANNE_3F
        # Jump to z, .useFunction1
        # Compare A with ROCKET_HIDEOUT_B1F
        # Jump to z, .useFunction2
        # Compare A with ROCKET_HIDEOUT_B2F
        # Jump to z, .useFunction2
        # Compare A with ROCKET_HIDEOUT_B4F
        # Jump to z, .useFunction2
        # Compare A with ROCK_TUNNEL_1F
        # Jump to z, .useFunction2
        self.A = [wCurMapTileset]
        self.A = self.A & self.A  #  outside tileset (OVERWORLD)
        # Jump to z, .useFunction2
        # Compare A with SHIP  #  S.S. Anne tileset
        # Jump to z, .useFunction2
        # Compare A with SHIP_PORT  #  Vermilion Port tileset
        # Jump to z, .useFunction2
        # Compare A with PLATEAU  #  Indigo Plateau tileset
        # Jump to z, .useFunction2
        # .useFunction1

        self.HL = IsPlayerFacingEdgeOfMap
        # Jump to .doBankswitch
        # .useFunction2

        self.HL = IsWarpTileInFrontOfPlayer
        # .doBankswitch

        self.B = BANK(IsWarpTileInFrontOfPlayer)
        # Jump to Bankswitch
        # 

        # LABEL: MapEntryAfterBattle:
        # 	farcall IsPlayerStandingOnWarp ; for enabling warp testing after collisions

        self.A = [wMapPalOffset]
        self.A = self.A & self.A
        # Jump to z, GBFadeInFromWhite
        # Jump to LoadGBPal
        # 

        # LABEL: HandleBlackOut:
        # ; For when all the player's pokemon faint.

        # ; Does not print the "blacked out" message.

        # self.GBFadeOutToBlack()
        self.A = 0x08
        # self.StopMusic()
        self.HL = wStatusFlags4
        # 	res BIT_BATTLE_OVER_OR_BLACKOUT, [hl]

        self.A = BANK(ResetStatusAndHalveMoneyOnBlackout)  #  also BANK(PrepareForSpecialWarp) and BANK(SpecialEnterMap)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.ResetStatusAndHalveMoneyOnBlackout()
        # self.PrepareForSpecialWarp()
        # self.PlayDefaultMusicFadeOutCurrent()
        # Jump to SpecialEnterMap
        # 

        # LABEL: StopMusic:
        # 	ld [wAudioFadeOutControl], a

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # .wait

        self.A = [wAudioFadeOutControl]
        self.A = self.A & self.A
        # Jump to nz, .wait
        # Jump to StopAllSounds
        # 

        # LABEL: HandleFlyWarpOrDungeonWarp:
        # self.UpdateSprites()
        # self.Delay3()
        self.A = 0
        # 	ld [wBattleResult], a

        # 	ld [wWalkBikeSurfState], a

        # 	ld [wIsInBattle], a

        # 	ld [wMapPalOffset], a

        self.HL = wStatusFlags6
        # 	set BIT_FLY_OR_DUNGEON_WARP, [hl]

        # 	res BIT_ALWAYS_ON_BIKE, [hl]

        # self.LeaveMapAnim()
        self.A = BANK(PrepareForSpecialWarp)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.PrepareForSpecialWarp()
        # Jump to SpecialEnterMap
        # 

        # LABEL: LeaveMapAnim:
        # 	farjp _LeaveMapAnim

        # 

        # LABEL: LoadPlayerSpriteGraphics:
        # ; Load sprite graphics based on whether the player is standing, biking, or surfing.

        # 

        # 	; 0: standing

        # 	; 1: biking

        # 	; 2: surfing

        # 

        self.A = [wWalkBikeSurfState]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .ridingBike
        # 

        # 	ldh a, [hTileAnimations]

        self.A = self.A & self.A
        # Jump to nz, .determineGraphics
        # Jump to .startWalking
        # 

        # .ridingBike

        # 	; If the bike can't be used,

        # 	; start walking instead.

        # self.IsBikeRidingAllowed()
        # Jump to c, .determineGraphics
        # 

        # .startWalking

        self.A = 0
        # 	ld [wWalkBikeSurfState], a

        # 	ld [wWalkBikeSurfStateCopy], a

        # Jump to LoadWalkingPlayerSpriteGraphics
        # 

        # .determineGraphics

        self.A = [wWalkBikeSurfState]
        self.A = self.A & self.A
        # Jump to z, LoadWalkingPlayerSpriteGraphics
        self.A = (self.A - 1) & 0xFF
        # Jump to z, LoadBikePlayerSpriteGraphics
        self.A = (self.A - 1) & 0xFF
        # Jump to z, LoadSurfingPlayerSpriteGraphics
        # Jump to LoadWalkingPlayerSpriteGraphics
        # 

        # LABEL: IsBikeRidingAllowed:
        # ; The bike can be used on Route 23 and Indigo Plateau,

        # ; or maps with tilesets in BikeRidingTilesets.

        # ; Return carry if biking is allowed.

        # 

        self.A = [wCurMap]
        # Compare A with ROUTE_23
        # Jump to z, .allowed
        # Compare A with INDIGO_PLATEAU
        # Jump to z, .allowed
        # 

        self.A = [wCurMapTileset]
        self.B = self.A
        self.HL = BikeRidingTilesets
        # .loop

        self.A = [hli]
        # Compare A with b
        # Jump to z, .allowed
        self.A = (self.A + 1) & 0xFF
        # Jump to nz, .loop
        self.A = self.A & self.A
        return
        # 

        # .allowed

        # 	scf

        return
        # 

        # INCLUDE "data/tilesets/bike_riding_tilesets.asm"

        # 

        # ; load the tile pattern data of the current tileset into VRAM

        # LABEL: LoadTilesetTilePatternData:
        self.A = [wTilesetGfxPtr]
        self.L = self.A
        self.A = [wTilesetGfxPtr + 1]
        self.H = self.A
        self.DE = vTileset
        self.BC = 0x600
        self.A = [wTilesetBank]
        # Jump to FarCopyData2
        # 

        # ; this loads the current map's complete tile map (which references blocks, not individual tiles) to wOverworldMap

        # ; it can also load partial tile maps of connected maps into a border of length 3 around the current map

        # LABEL: LoadTileBlockMap:
        # ; fill wOverworldMap-wOverworldMapEnd with the background tile

        self.HL = wOverworldMap
        self.A = [wMapBackgroundTile]
        self.D = self.A
        self.BC = wOverworldMapEnd - wOverworldMap
        # .backgroundTileLoop

        self.A = self.D
        # 	ld [hli], a

        self.BC = (self.BC - 1) & 0xFF
        self.A = self.C
        self.A = self.A | self.B
        # Jump to nz, .backgroundTileLoop
        # ; load tile map of current map (made of tile block IDs)

        # ; a 3-byte border at the edges of the map is kept so that there is space for map connections

        self.HL = wOverworldMap
        self.A = [wCurMapWidth]
        # 	ldh [hMapWidth], a

        # 	add MAP_BORDER * 2 ; east and west

        # 	ldh [hMapStride], a ; map width + border

        self.B = 0
        self.C = self.A
        # ; make space for north border (next 3 lines)

        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.C = MAP_BORDER
        self.HL = (self.HL + BC) & 0xFF  #  this puts us past the (west) border
        self.A = [wCurMapDataPtr]  #  tile map pointer
        self.E = self.A
        self.A = [wCurMapDataPtr + 1]
        self.D = self.A  #  de = tile map pointer
        self.A = [wCurMapHeight]
        self.B = self.A
        # .rowLoop ; copy one row each iteration

        # Stack operation: push hl
        # 	ldh a, [hMapWidth] ; map width (without border)

        self.C = self.A
        # .rowInnerLoop

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .rowInnerLoop
        # ; add the map width plus the border to the base address of the current row to get the next row's address

        # Stack operation: pop hl
        # 	ldh a, [hMapStride] ; map width + border

        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .rowLoop
        # .northConnection

        self.A = [wNorthConnectedMap]
        # Compare A with $ff
        # Jump to z, .southConnection
        # self.SwitchToMapRomBank()
        self.A = [wNorthConnectionStripSrc]
        self.L = self.A
        self.A = [wNorthConnectionStripSrc + 1]
        self.H = self.A
        self.A = [wNorthConnectionStripDest]
        self.E = self.A
        self.A = [wNorthConnectionStripDest + 1]
        self.D = self.A
        self.A = [wNorthConnectionStripLength]
        # 	ldh [hNorthSouthConnectionStripWidth], a

        self.A = [wNorthConnectedMapWidth]
        # 	ldh [hNorthSouthConnectedMapWidth], a

        # self.LoadNorthSouthConnectionsTileMap()
        # .southConnection

        self.A = [wSouthConnectedMap]
        # Compare A with $ff
        # Jump to z, .westConnection
        # self.SwitchToMapRomBank()
        self.A = [wSouthConnectionStripSrc]
        self.L = self.A
        self.A = [wSouthConnectionStripSrc + 1]
        self.H = self.A
        self.A = [wSouthConnectionStripDest]
        self.E = self.A
        self.A = [wSouthConnectionStripDest + 1]
        self.D = self.A
        self.A = [wSouthConnectionStripLength]
        # 	ldh [hNorthSouthConnectionStripWidth], a

        self.A = [wSouthConnectedMapWidth]
        # 	ldh [hNorthSouthConnectedMapWidth], a

        # self.LoadNorthSouthConnectionsTileMap()
        # .westConnection

        self.A = [wWestConnectedMap]
        # Compare A with $ff
        # Jump to z, .eastConnection
        # self.SwitchToMapRomBank()
        self.A = [wWestConnectionStripSrc]
        self.L = self.A
        self.A = [wWestConnectionStripSrc + 1]
        self.H = self.A
        self.A = [wWestConnectionStripDest]
        self.E = self.A
        self.A = [wWestConnectionStripDest + 1]
        self.D = self.A
        self.A = [wWestConnectionStripLength]
        self.B = self.A
        self.A = [wWestConnectedMapWidth]
        # 	ldh [hEastWestConnectedMapWidth], a

        # self.LoadEastWestConnectionsTileMap()
        # .eastConnection

        self.A = [wEastConnectedMap]
        # Compare A with $ff
        # Jump to z, .done
        # self.SwitchToMapRomBank()
        self.A = [wEastConnectionStripSrc]
        self.L = self.A
        self.A = [wEastConnectionStripSrc + 1]
        self.H = self.A
        self.A = [wEastConnectionStripDest]
        self.E = self.A
        self.A = [wEastConnectionStripDest + 1]
        self.D = self.A
        self.A = [wEastConnectionStripLength]
        self.B = self.A
        self.A = [wEastConnectedMapWidth]
        # 	ldh [hEastWestConnectedMapWidth], a

        # self.LoadEastWestConnectionsTileMap()
        # .done

        return
        # 

        # LABEL: LoadNorthSouthConnectionsTileMap:
        self.C = MAP_BORDER
        # .loop

        # Stack operation: push de
        # Stack operation: push hl
        # 	ldh a, [hNorthSouthConnectionStripWidth]

        self.B = self.A
        # .innerLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .innerLoop
        # Stack operation: pop hl
        # Stack operation: pop de
        # 	ldh a, [hNorthSouthConnectedMapWidth]

        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry1
        self.H = (self.H + 1) & 0xFF
        # .noCarry1

        self.A = [wCurMapWidth]
        # 	add MAP_BORDER * 2

        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry2
        self.D = (self.D + 1) & 0xFF
        # .noCarry2

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: LoadEastWestConnectionsTileMap:
        # Stack operation: push hl
        # Stack operation: push de
        self.C = MAP_BORDER
        # .innerLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .innerLoop
        # Stack operation: pop de
        # Stack operation: pop hl
        # 	ldh a, [hEastWestConnectedMapWidth]

        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry1
        self.H = (self.H + 1) & 0xFF
        # .noCarry1

        self.A = [wCurMapWidth]
        # 	add MAP_BORDER * 2

        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry2
        self.D = (self.D + 1) & 0xFF
        # .noCarry2

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, LoadEastWestConnectionsTileMap
        return
        # 

        # ; function to check if there is a sign or sprite in front of the player

        # ; if so, it is stored in [hTextID]

        # ; if not, [hTextID] is set to 0

        # LABEL: IsSpriteOrSignInFrontOfPlayer:
        self.A = 0
        # 	ldh [hTextID], a

        self.A = [wNumSigns]
        self.A = self.A & self.A
        # Jump to z, .extendRangeOverCounter
        # ; if there are signs

        # 	predef GetTileAndCoordsInFrontOfPlayer ; get the coordinates in front of the player in de

        self.HL = wSignCoords
        self.A = [wNumSigns]
        self.B = self.A
        self.C = 0
        # .signLoop

        self.C = (self.C + 1) & 0xFF
        self.A = [hli]  #  sign Y
        # Compare A with d
        # Jump to z, .yCoordMatched
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .retry
        # .yCoordMatched

        self.A = [hli]  #  sign X
        # Compare A with e
        # Jump to nz, .retry
        # .xCoordMatched

        # ; found sign

        # Stack operation: push hl
        # Stack operation: push bc
        self.HL = wSignTextIDs
        self.B = 0
        self.C = (self.C - 1) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ldh [hTextID], a ; store sign text ID

        # Stack operation: pop bc
        # Stack operation: pop hl
        return
        # .retry

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .signLoop
        # ; check if the player is front of a counter in a pokemon center, pokemart, etc. and if so, extend the range at which he can talk to the NPC

        # .extendRangeOverCounter

        # 	predef GetTileAndCoordsInFrontOfPlayer ; get the tile in front of the player in c

        self.HL = wTilesetTalkingOverTiles  #  list of tiles that extend talking range (counter tiles)
        self.B = 3
        self.D = 0x20  #  talking range in pixels (long range)
        # .counterTilesLoop

        self.A = [hli]
        # Compare A with c
        # Jump to z, IsSpriteInFrontOfPlayer2  #  jumps if the tile in front of the player is a counter tile
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .counterTilesLoop
        # 

        # ; part of the above function, but sometimes its called on its own, when signs are irrelevant

        # ; the caller must zero [hTextID]

        # LABEL: IsSpriteInFrontOfPlayer:
        self.D = 0x10  #  talking range in pixels (normal range)
        # LABEL: IsSpriteInFrontOfPlayer2:
        # 	lb bc, $3c, $40 ; Y and X position of player sprite

        self.A = [wSpritePlayerStateData1FacingDirection]
        # .checkIfPlayerFacingUp

        # Compare A with SPRITE_FACING_UP
        # Jump to nz, .checkIfPlayerFacingDown
        # ; facing up

        self.A = self.B
        self.A = (self.A - self.D) & 0xFF
        self.B = self.A
        self.A = PLAYER_DIR_UP
        # Jump to .doneCheckingDirection
        # 

        # .checkIfPlayerFacingDown

        # Compare A with SPRITE_FACING_DOWN
        # Jump to nz, .checkIfPlayerFacingRight
        # ; facing down

        self.A = self.B
        # 	add d

        self.B = self.A
        self.A = PLAYER_DIR_DOWN
        # Jump to .doneCheckingDirection
        # 

        # .checkIfPlayerFacingRight

        # Compare A with SPRITE_FACING_RIGHT
        # Jump to nz, .playerFacingLeft
        # ; facing right

        self.A = self.C
        # 	add d

        self.C = self.A
        self.A = PLAYER_DIR_RIGHT
        # Jump to .doneCheckingDirection
        # 

        # .playerFacingLeft

        # ; facing left

        self.A = self.C
        self.A = (self.A - self.D) & 0xFF
        self.C = self.A
        self.A = PLAYER_DIR_LEFT
        # .doneCheckingDirection

        # 	ld [wPlayerDirection], a

        self.A = [wNumSprites]  #  number of sprites
        self.A = self.A & self.A
        # 	ret z

        # ; if there are sprites

        self.HL = wSprite01StateData1
        self.D = self.A
        self.E = 0x01
        # .spriteLoop

        # Stack operation: push hl
        self.A = [hli]  #  image (0 if no sprite)
        self.A = self.A & self.A
        # Jump to z, .nextSprite
        self.L = (self.L + 1) & 0xFF
        self.A = [hli]  #  sprite visibility
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .nextSprite
        self.L = (self.L + 1) & 0xFF
        self.A = [hli]  #  Y location
        # Compare A with b
        # Jump to nz, .nextSprite
        self.L = (self.L + 1) & 0xFF
        self.A = [hl]  #  X location
        # Compare A with c
        # Jump to z, .foundSpriteInFrontOfPlayer
        # .nextSprite

        # Stack operation: pop hl
        self.A = self.L
        # 	add $10

        self.L = self.A
        self.E = (self.E + 1) & 0xFF
        self.D = (self.D - 1) & 0xFF
        # Jump to nz, .spriteLoop
        return
        # .foundSpriteInFrontOfPlayer

        # Stack operation: pop hl
        self.A = self.L
        self.A = self.A & $F0
        self.A = (self.A + 1) & 0xFF
        self.L = self.A  #  hl = x#SPRITESTATEDATA1_MOVEMENTSTATUS
        # 	set BIT_FACE_PLAYER, [hl]

        self.A = self.E
        # 	ldh [hTextID], a

        return
        # 

        # ; function to check if the player will jump down a ledge and check if the tile ahead is passable (when not surfing)

        # ; sets the carry flag if there is a collision, and unsets it if there isn't a collision

        # LABEL: CollisionCheckOnLand:
        self.A = [wMovementFlags]
        # 	bit BIT_LEDGE_OR_FISHING, a

        # Jump to nz, .noCollision
        # ; if not jumping a ledge

        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # Jump to nz, .noCollision  #  no collisions when the player's movements are being controlled by the game
        self.A = [wPlayerDirection]  #  the direction that the player is trying to go in
        self.D = self.A
        self.A = [wSpritePlayerStateData1CollisionData]
        self.A = self.A & self.D  #  check if a sprite is in the direction the player is trying to go
        # Jump to nz, .collision
        self.A = 0
        # 	ldh [hTextID], a

        # self.IsSpriteInFrontOfPlayer()  #  check for sprite collisions again? when does the above check fail to detect a sprite collision?
        # 	ldh a, [hTextID]

        self.A = self.A & self.A  #  was there a sprite collision?
        # Jump to nz, .collision
        # ; if no sprite collision

        self.HL = TilePairCollisionsLand
        # self.CheckForJumpingAndTilePairCollisions()
        # Jump to c, .collision
        # self.CheckTilePassable()
        # Jump to nc, .noCollision
        # .collision

        self.A = [wChannelSoundIDs + CHAN5]
        # Compare A with SFX_COLLISION  #  check if collision sound is already playing
        # Jump to z, .setCarry
        self.A = SFX_COLLISION
        # self.PlaySound()  #  play collision sound (if it's not already playing)
        # .setCarry

        # 	scf

        return
        # .noCollision

        self.A = self.A & self.A
        return
        # 

        # ; function that checks if the tile in front of the player is passable

        # ; clears carry if it is, sets carry if not

        # LABEL: CheckTilePassable:
        # 	predef GetTileAndCoordsInFrontOfPlayer ; get tile in front of player

        self.A = [wTileInFrontOfPlayer]  #  tile in front of player
        self.C = self.A
        self.HL = wTilesetCollisionPtr  #  pointer to list of passable tiles
        self.A = [hli]
        self.H = [hl]
        self.L = self.A  #  hl now points to passable tiles
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .tileNotPassable
        # Compare A with c
        # 	ret z

        # Jump to .loop
        # .tileNotPassable

        # 	scf

        return
        # 

        # ; check if the player is going to jump down a small ledge

        # ; and check for collisions that only occur between certain pairs of tiles

        # ; Input: hl - address of directional collision data

        # ; sets carry if there is a collision and unsets carry if not

        # LABEL: CheckForJumpingAndTilePairCollisions:
        # Stack operation: push hl
        # 	predef GetTileAndCoordsInFrontOfPlayer ; get the tile in front of the player

        # Stack operation: push de
        # Stack operation: push bc
        # 	farcall HandleLedges ; check if the player is trying to jump a ledge

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = self.A & self.A
        self.A = [wMovementFlags]
        # 	bit BIT_LEDGE_OR_FISHING, a

        # 	ret nz

        # ; if not jumping

        # 

        # LABEL: CheckForTilePairCollisions2:
        # 	lda_coord 8, 9 ; tile the player is on

        # 	ld [wTilePlayerStandingOn], a

        # 

        # LABEL: CheckForTilePairCollisions:
        self.A = [wTileInFrontOfPlayer]
        self.C = self.A
        # .tilePairCollisionLoop

        self.A = [wCurMapTileset]
        self.B = self.A
        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .noMatch
        # Compare A with b
        # Jump to z, .tilesetMatches
        self.HL = (self.HL + 1) & 0xFF
        # .retry

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .tilePairCollisionLoop
        # .tilesetMatches

        self.A = [wTilePlayerStandingOn]  #  tile the player is on
        self.B = self.A
        self.A = [hl]
        # Compare A with b
        # Jump to z, .currentTileMatchesFirstInPair
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with b
        # Jump to z, .currentTileMatchesSecondInPair
        # Jump to .retry
        # .currentTileMatchesFirstInPair

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with c
        # Jump to z, .foundMatch
        # Jump to .tilePairCollisionLoop
        # .currentTileMatchesSecondInPair

        self.HL = (self.HL - 1) & 0xFF
        self.A = [hli]
        # Compare A with c
        self.HL = (self.HL + 1) & 0xFF
        # Jump to nz, .tilePairCollisionLoop
        # .foundMatch

        # 	scf

        return
        # .noMatch

        self.A = self.A & self.A
        return
        # 

        # INCLUDE "data/tilesets/pair_collision_tile_ids.asm"

        # 

        # ; this builds a tile map from the tile block map based on the current X/Y coordinates of the player's character

        # LABEL: LoadCurrentMapView:
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = [wTilesetBank]  #  tile data ROM bank
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a ; switch to ROM bank that contains tile data

        self.A = [wCurrentTileBlockMapViewPointer]  #  address of upper left corner of current map view
        self.E = self.A
        self.A = [wCurrentTileBlockMapViewPointer + 1]
        self.D = self.A
        self.HL = wSurroundingTiles
        self.B = SCREEN_BLOCK_HEIGHT
        # .rowLoop ; each loop iteration fills in one row of tile blocks

        # Stack operation: push hl
        # Stack operation: push de
        self.C = 0xSCREEN_BLOCK_WIDT
        # .rowInnerLoop ; loop to draw each tile block of the current row

        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        self.A = [de]
        self.C = self.A  #  tile block number
        # self.DrawTileBlock()
        # Stack operation: pop hl
        # Stack operation: pop de
        # Stack operation: pop bc
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .rowInnerLoop
        # ; update tile block map pointer to next row's address

        # Stack operation: pop de
        self.A = [wCurMapWidth]
        # 	add MAP_BORDER * 2

        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        # ; update tile map pointer to next row's address

        # Stack operation: pop hl
        self.A = SURROUNDING_WIDTH * BLOCK_HEIGHT
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry2
        self.H = (self.H + 1) & 0xFF
        # .noCarry2

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .rowLoop
        self.HL = wSurroundingTiles
        self.BC = 0
        # .adjustForYCoordWithinTileBlock

        self.A = [wYBlockCoord]
        self.A = self.A & self.A
        # Jump to z, .adjustForXCoordWithinTileBlock
        self.BC = SURROUNDING_WIDTH * 2
        self.HL = (self.HL + BC) & 0xFF
        # .adjustForXCoordWithinTileBlock

        self.A = [wXBlockCoord]
        self.A = self.A & self.A
        # Jump to z, .copyToVisibleAreaBuffer
        self.BC = BLOCK_WIDTH / 2
        self.HL = (self.HL + BC) & 0xFF
        # .copyToVisibleAreaBuffer

        # 	decoord 0, 0 ; base address for the tiles that are directly transferred to VRAM during V-blank

        self.B = SCREEN_HEIGHT
        # .rowLoop2

        self.C = 0xSCREEN_WIDT
        # .rowInnerLoop2

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .rowInnerLoop2
        self.A = 0xSURROUNDING_WIDTH - SCREEN_WIDT
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry3
        self.H = (self.H + 1) & 0xFF
        # .noCarry3

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .rowLoop2
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a ; restore previous ROM bank

        return
        # 

        # LABEL: AdvancePlayerSprite:
        self.A = [wSpritePlayerStateData1YStepVector]
        self.B = self.A
        self.A = [wSpritePlayerStateData1XStepVector]
        self.C = self.A
        self.HL = wWalkCounter  #  walking animation counter
        # 	dec [hl]

        # Jump to nz, .afterUpdateMapCoords
        # ; if it's the end of the animation, update the player's map coordinates

        self.A = [wYCoord]
        # 	add b

        # 	ld [wYCoord], a

        self.A = [wXCoord]
        # 	add c

        # 	ld [wXCoord], a

        # .afterUpdateMapCoords

        self.A = [wWalkCounter]  #  walking animation counter
        # Compare A with $07
        # Jump to nz, .scrollBackgroundAndSprites
        # ; if this is the first iteration of the animation

        self.A = self.C
        # Compare A with $01
        # Jump to nz, .checkIfMovingWest
        # ; moving east

        self.A = [wMapViewVRAMPointer]
        self.E = self.A
        self.A = self.A & $E0
        self.D = self.A
        self.A = self.E
        # 	add $02

        self.A = self.A & $1F
        self.A = self.A | self.D
        # 	ld [wMapViewVRAMPointer], a

        # Jump to .adjustXCoordWithinBlock
        # .checkIfMovingWest

        # Compare A with $ff
        # Jump to nz, .checkIfMovingSouth
        # ; moving west

        self.A = [wMapViewVRAMPointer]
        self.E = self.A
        self.A = self.A & $E0
        self.D = self.A
        self.A = self.E
        self.A = (self.A - $02) & 0xFF
        self.A = self.A & $1F
        self.A = self.A | self.D
        # 	ld [wMapViewVRAMPointer], a

        # Jump to .adjustXCoordWithinBlock
        # .checkIfMovingSouth

        self.A = self.B
        # Compare A with $01
        # Jump to nz, .checkIfMovingNorth
        # ; moving south

        self.A = [wMapViewVRAMPointer]
        # 	add $40

        # 	ld [wMapViewVRAMPointer], a

        # Jump to nc, .adjustXCoordWithinBlock
        self.A = [wMapViewVRAMPointer + 1]
        self.A = (self.A + 1) & 0xFF
        self.A = self.A & $03
        self.A = self.A | $98
        # 	ld [wMapViewVRAMPointer + 1], a

        # Jump to .adjustXCoordWithinBlock
        # .checkIfMovingNorth

        # Compare A with $ff
        # Jump to nz, .adjustXCoordWithinBlock
        # ; moving north

        self.A = [wMapViewVRAMPointer]
        self.A = (self.A - $40) & 0xFF
        # 	ld [wMapViewVRAMPointer], a

        # Jump to nc, .adjustXCoordWithinBlock
        self.A = [wMapViewVRAMPointer + 1]
        self.A = (self.A - 1) & 0xFF
        self.A = self.A & $03
        self.A = self.A | $98
        # 	ld [wMapViewVRAMPointer + 1], a

        # .adjustXCoordWithinBlock

        self.A = self.C
        self.A = self.A & self.A
        # Jump to z, .pointlessJump  #  mistake?
        # .pointlessJump

        self.HL = wXBlockCoord
        self.A = [hl]
        # 	add c

        # 	ld [hl], a

        # Compare A with $02
        # Jump to nz, .checkForMoveToWestBlock
        # ; moved into the tile block to the east

        self.A = 0
        # 	ld [hl], a

        self.HL = wXOffsetSinceLastSpecialWarp
        # 	inc [hl]

        self.DE = wCurrentTileBlockMapViewPointer
        # self.MoveTileBlockMapPointerEast()
        # Jump to .updateMapView
        # .checkForMoveToWestBlock

        # Compare A with $ff
        # Jump to nz, .adjustYCoordWithinBlock
        # ; moved into the tile block to the west

        self.A = 0x01
        # 	ld [hl], a

        self.HL = wXOffsetSinceLastSpecialWarp
        # 	dec [hl]

        self.DE = wCurrentTileBlockMapViewPointer
        # self.MoveTileBlockMapPointerWest()
        # Jump to .updateMapView
        # .adjustYCoordWithinBlock

        self.HL = wYBlockCoord
        self.A = [hl]
        # 	add b

        # 	ld [hl], a

        # Compare A with $02
        # Jump to nz, .checkForMoveToNorthBlock
        # ; moved into the tile block to the south

        self.A = 0
        # 	ld [hl], a

        self.HL = wYOffsetSinceLastSpecialWarp
        # 	inc [hl]

        self.DE = wCurrentTileBlockMapViewPointer
        self.A = [wCurMapWidth]
        # self.MoveTileBlockMapPointerSouth()
        # Jump to .updateMapView
        # .checkForMoveToNorthBlock

        # Compare A with $ff
        # Jump to nz, .updateMapView
        # ; moved into the tile block to the north

        self.A = 0x01
        # 	ld [hl], a

        self.HL = wYOffsetSinceLastSpecialWarp
        # 	dec [hl]

        self.DE = wCurrentTileBlockMapViewPointer
        self.A = [wCurMapWidth]
        # self.MoveTileBlockMapPointerNorth()
        # .updateMapView

        # self.LoadCurrentMapView()
        self.A = [wSpritePlayerStateData1YStepVector]
        # Compare A with $01
        # Jump to nz, .checkIfMovingNorth2
        # ; if moving south

        # self.ScheduleSouthRowRedraw()
        # Jump to .scrollBackgroundAndSprites
        # .checkIfMovingNorth2

        # Compare A with $ff
        # Jump to nz, .checkIfMovingEast2
        # ; if moving north

        # self.ScheduleNorthRowRedraw()
        # Jump to .scrollBackgroundAndSprites
        # .checkIfMovingEast2

        self.A = [wSpritePlayerStateData1XStepVector]
        # Compare A with $01
        # Jump to nz, .checkIfMovingWest2
        # ; if moving east

        # self.ScheduleEastColumnRedraw()
        # Jump to .scrollBackgroundAndSprites
        # .checkIfMovingWest2

        # Compare A with $ff
        # Jump to nz, .scrollBackgroundAndSprites
        # ; if moving west

        # self.ScheduleWestColumnRedraw()
        # .scrollBackgroundAndSprites

        self.A = [wSpritePlayerStateData1YStepVector]
        self.B = self.A
        self.A = [wSpritePlayerStateData1XStepVector]
        self.C = self.A
        # 	sla b

        # 	sla c

        # 	ldh a, [hSCY]

        # 	add b

        # 	ldh [hSCY], a ; update background scroll Y

        # 	ldh a, [hSCX]

        # 	add c

        # 	ldh [hSCX], a ; update background scroll X

        # ; shift all the sprites in the direction opposite of the player's motion

        # ; so that the player appears to move relative to them

        self.HL = wSprite01StateData1YPixels
        self.A = [wNumSprites]  #  number of sprites
        self.A = self.A & self.A  #  are there any sprites?
        # Jump to z, .done
        self.E = self.A
        # .spriteShiftLoop

        self.A = [hl]
        self.A = (self.A - self.B) & 0xFF
        # 	ld [hli], a

        self.L = (self.L + 1) & 0xFF
        self.A = [hl]
        self.A = (self.A - self.C) & 0xFF
        # 	ld [hl], a

        self.A = 0x0e
        # 	add l

        self.L = self.A
        self.E = (self.E - 1) & 0xFF
        # Jump to nz, .spriteShiftLoop
        # .done

        return
        # 

        # ; the following four functions are used to move the pointer to the upper left

        # ; corner of the tile block map in the direction of motion

        # 

        # LABEL: MoveTileBlockMapPointerEast:
        self.A = [de]
        # 	add $01

        # 	ld [de], a

        # 	ret nc

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.A = (self.A + 1) & 0xFF
        # 	ld [de], a

        return
        # 

        # LABEL: MoveTileBlockMapPointerWest:
        self.A = [de]
        self.A = (self.A - $01) & 0xFF
        # 	ld [de], a

        # 	ret nc

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.A = (self.A - 1) & 0xFF
        # 	ld [de], a

        return
        # 

        # LABEL: MoveTileBlockMapPointerSouth:
        # 	add MAP_BORDER * 2

        self.B = self.A
        self.A = [de]
        # 	add b

        # 	ld [de], a

        # 	ret nc

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.A = (self.A + 1) & 0xFF
        # 	ld [de], a

        return
        # 

        # LABEL: MoveTileBlockMapPointerNorth:
        # 	add MAP_BORDER * 2

        self.B = self.A
        self.A = [de]
        self.A = (self.A - self.B) & 0xFF
        # 	ld [de], a

        # 	ret nc

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.A = (self.A - 1) & 0xFF
        # 	ld [de], a

        return
        # 

        # ; the following 6 functions are used to tell the V-blank handler to redraw

        # ; the portion of the map that was newly exposed due to the player's movement

        # 

        # LABEL: ScheduleNorthRowRedraw:
        # 	hlcoord 0, 0

        # self.CopyToRedrawRowOrColumnSrcTiles()
        self.A = [wMapViewVRAMPointer]
        # 	ldh [hRedrawRowOrColumnDest], a

        self.A = [wMapViewVRAMPointer + 1]
        # 	ldh [hRedrawRowOrColumnDest + 1], a

        self.A = REDRAW_ROW
        # 	ldh [hRedrawRowOrColumnMode], a

        return
        # 

        # LABEL: CopyToRedrawRowOrColumnSrcTiles:
        self.DE = wRedrawRowOrColumnSrcTiles
        self.C = 0x2 * SCREEN_WIDT
        # .loop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: ScheduleSouthRowRedraw:
        # 	hlcoord 0, 16

        # self.CopyToRedrawRowOrColumnSrcTiles()
        self.A = [wMapViewVRAMPointer]
        self.L = self.A
        self.A = [wMapViewVRAMPointer + 1]
        self.H = self.A
        self.BC = 0x200
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.H
        self.A = self.A & $03
        self.A = self.A | $98
        # 	ldh [hRedrawRowOrColumnDest + 1], a

        self.A = self.L
        # 	ldh [hRedrawRowOrColumnDest], a

        self.A = REDRAW_ROW
        # 	ldh [hRedrawRowOrColumnMode], a

        return
        # 

        # LABEL: ScheduleEastColumnRedraw:
        # 	hlcoord 18, 0

        # self.ScheduleColumnRedrawHelper()
        self.A = [wMapViewVRAMPointer]
        self.C = self.A
        self.A = self.A & $E0
        self.B = self.A
        self.A = self.C
        # 	add 18

        self.A = self.A & $1F
        self.A = self.A | self.B
        # 	ldh [hRedrawRowOrColumnDest], a

        self.A = [wMapViewVRAMPointer + 1]
        # 	ldh [hRedrawRowOrColumnDest + 1], a

        self.A = REDRAW_COL
        # 	ldh [hRedrawRowOrColumnMode], a

        return
        # 

        # LABEL: ScheduleColumnRedrawHelper:
        self.DE = wRedrawRowOrColumnSrcTiles
        self.C = SCREEN_HEIGHT
        # .loop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = SCREEN_WIDTH - 1
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: ScheduleWestColumnRedraw:
        # 	hlcoord 0, 0

        # self.ScheduleColumnRedrawHelper()
        self.A = [wMapViewVRAMPointer]
        # 	ldh [hRedrawRowOrColumnDest], a

        self.A = [wMapViewVRAMPointer + 1]
        # 	ldh [hRedrawRowOrColumnDest + 1], a

        self.A = REDRAW_COL
        # 	ldh [hRedrawRowOrColumnMode], a

        return
        # 

        # ; function to write the tiles that make up a tile block to memory

        # ; Input: c = tile block ID, hl = destination address

        # LABEL: DrawTileBlock:
        # Stack operation: push hl
        self.A = [wTilesetBlocksPtr]  #  pointer to tiles
        self.L = self.A
        self.A = [wTilesetBlocksPtr + 1]
        self.H = self.A
        self.A = self.C
        # 	swap a

        self.B = self.A
        self.A = self.A & $F0
        self.C = self.A
        self.A = self.B
        self.A = self.A & $0F
        self.B = self.A  #  bc = tile block ID * 0x10
        self.HL = (self.HL + BC) & 0xFF
        self.D = self.H
        self.E = self.L  #  de = address of the tile block's tiles
        # Stack operation: pop hl
        self.C = BLOCK_HEIGHT  #  4 loop iterations
        # .loop ; each loop iteration, write 4 tile numbers

        # Stack operation: push bc
        # REPT BLOCK_WIDTH - 1

        self.A = [de]
        # 	ld [hli], a

        self.DE = (self.DE + 1) & 0xFF
        # ENDR

        self.A = [de]
        # 	ld [hl], a

        self.DE = (self.DE + 1) & 0xFF
        self.BC = SURROUNDING_WIDTH - (BLOCK_WIDTH - 1)
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # ; function to update joypad state and simulate button presses

        # LABEL: JoypadOverworld:
        self.A = 0
        # 	ld [wSpritePlayerStateData1YStepVector], a

        # 	ld [wSpritePlayerStateData1XStepVector], a

        # self.RunMapScript()
        # self.Joypad()
        self.A = [wStatusFlags7]
        # 	bit BIT_TRAINER_BATTLE, a

        # Jump to nz, .notForcedDownwards
        self.A = [wCurMap]
        # Compare A with ROUTE_17  #  Cycling Road
        # Jump to nz, .notForcedDownwards
        # 	ldh a, [hJoyHeld]

        self.A = self.A & PAD_CTRL_PAD | PAD_B | PAD_A
        # Jump to nz, .notForcedDownwards
        self.A = PAD_DOWN
        # 	ldh [hJoyHeld], a ; on the cycling road, if there isn't a trainer and the player isn't pressing buttons, simulate a down press

        # .notForcedDownwards

        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_MOVEMENT_STATE, a

        # 	ret z

        # ; if simulating button presses

        # 	ldh a, [hJoyHeld]

        self.B = self.A
        self.A = [wOverrideSimulatedJoypadStatesMask]  #  bit mask for button presses that override simulated ones
        self.A = self.A & self.B
        # 	ret nz ; return if the simulated button presses are overridden

        self.HL = wSimulatedJoypadStatesIndex
        # 	dec [hl]

        self.A = [hl]
        # Compare A with $ff
        # Jump to z, .doneSimulating  #  if the end of the simulated button presses has been reached
        self.HL = wSimulatedJoypadStatesEnd
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.A = [hl]
        # 	ldh [hJoyHeld], a ; store simulated button press in joypad state

        self.A = self.A & self.A
        # 	ret nz

        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyReleased], a

        return
        # 

        # ; if done simulating button presses

        # .doneSimulating

        self.A = 0
        # 	ld [wUnusedOverrideSimulatedJoypadStatesIndex], a

        # 	ld [wSimulatedJoypadStatesIndex], a

        # 	ld [wSimulatedJoypadStatesEnd], a

        # 	ld [wJoyIgnore], a

        # 	ldh [hJoyHeld], a

        self.HL = wMovementFlags
        self.A = [hl]
        self.A = self.A & (1 << BIT_SPINNING) | (1 << BIT_LEDGE_OR_FISHING) | (1 << 5) | (1 << 4) | (1 << 3)
        # 	ld [hl], a

        self.HL = wStatusFlags5
        # 	res BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        return
        # 

        # ; function to check the tile ahead to determine if the character should get on land or keep surfing

        # ; sets carry if there is a collision and clears carry otherwise

        # ; It seems that this function has a bug in it, but due to luck, it doesn't

        # ; show up. After detecting a sprite collision, it jumps to the code that

        # ; checks if the next tile is passable instead of just directly jumping to the

        # ; "collision detected" code. However, it doesn't store the next tile in c,

        # ; so the old value of c is used. 2429 is always called before this function,

        # ; and 2429 always sets c to 0xF0. There is no 0xF0 background tile, so it

        # ; is considered impassable and it is detected as a collision.

        # LABEL: CollisionCheckOnWater:
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_MOVEMENT_STATE, a

        # Jump to nz, .noCollision  #  return and clear carry if button presses are being simulated
        self.A = [wPlayerDirection]  #  the direction that the player is trying to go in
        self.D = self.A
        self.A = [wSpritePlayerStateData1CollisionData]
        self.A = self.A & self.D  #  check if a sprite is in the direction the player is trying to go
        # Jump to nz, .checkIfNextTileIsPassable  #  bug?
        self.HL = TilePairCollisionsWater
        # self.CheckForJumpingAndTilePairCollisions()
        # Jump to c, .collision
        # 	predef GetTileAndCoordsInFrontOfPlayer ; get tile in front of player (puts it in c and [wTileInFrontOfPlayer])

        self.A = [wTileInFrontOfPlayer]  #  tile in front of player
        # Compare A with $14  #  water tile
        # Jump to z, .noCollision  #  keep surfing if it's a water tile
        # Compare A with $32  #  either the left tile of the S.S. Anne boarding platform or the tile on eastern coastlines (depending on the current tileset)
        # Jump to z, .checkIfVermilionDockTileset
        # Compare A with $48  #  tile on right on coast lines in Safari Zone
        # Jump to z, .noCollision  #  keep surfing
        # ; check if the [land] tile in front of the player is passable

        # .checkIfNextTileIsPassable

        self.HL = wTilesetCollisionPtr  #  pointer to list of passable tiles
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .collision
        # Compare A with c
        # Jump to z, .stopSurfing  #  stop surfing if the tile is passable
        # Jump to .loop
        # .collision

        self.A = [wChannelSoundIDs + CHAN5]
        # Compare A with SFX_COLLISION  #  check if collision sound is already playing
        # Jump to z, .setCarry
        self.A = SFX_COLLISION
        # self.PlaySound()  #  play collision sound (if it's not already playing)
        # .setCarry

        # 	scf

        # Jump to .done
        # .noCollision

        self.A = self.A & self.A
        # .done

        return
        # .stopSurfing

        self.A = 0
        # 	ld [wWalkBikeSurfState], a

        # self.LoadPlayerSpriteGraphics()
        # self.PlayDefaultMusic()
        # Jump to .noCollision
        # .checkIfVermilionDockTileset

        self.A = [wCurMapTileset]
        # Compare A with SHIP_PORT  #  Vermilion Dock tileset
        # Jump to nz, .noCollision  #  keep surfing if it's not the boarding platform tile
        # Jump to .stopSurfing  #  if it is the boarding platform tile, stop surfing
        # 

        # ; function to run the current map's script

        # LABEL: RunMapScript:
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	farcall TryPushingBoulder

        self.A = [wMiscFlags]
        # 	bit BIT_BOULDER_DUST, a

        # Jump to z, .afterBoulderEffect
        # 	farcall DoBoulderDustAnimation

        # .afterBoulderEffect

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        # self.RunNPCMovementScript()
        self.A = [wCurMap]  #  current map number
        # self.SwitchToMapRomBank()  #  change to the ROM bank the map's data is in
        self.HL = wCurMapScriptPtr
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = .return
        # Stack operation: push de
        # Jump to hl  #  jump to script
        # .return

        return
        # 

        # LABEL: LoadWalkingPlayerSpriteGraphics:
        self.DE = RedSprite
        self.HL = vNPCSprites
        # Jump to LoadPlayerSpriteGraphicsCommon
        # 

        # LABEL: LoadSurfingPlayerSpriteGraphics:
        self.DE = SeelSprite
        self.HL = vNPCSprites
        # Jump to LoadPlayerSpriteGraphicsCommon
        # 

        # LABEL: LoadBikePlayerSpriteGraphics:
        self.DE = RedBikeSprite
        self.HL = vNPCSprites
        # 

        # LABEL: LoadPlayerSpriteGraphicsCommon:
        # Stack operation: push de
        # Stack operation: push hl
        # 	lb bc, BANK(RedSprite), $0c

        # self.CopyVideoData()
        # Stack operation: pop hl
        # Stack operation: pop de
        self.A = 0xc0
        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        # 	set 3, h ; add $800 ($80 tiles) to hl (1 << 3 == $8)

        # 	lb bc, BANK(RedSprite), $0c

        # Jump to CopyVideoData
        # 

        # ; function to load data from the map header

        # LABEL: LoadMapHeader:
        # 	farcall MarkTownVisitedAndLoadMissableObjects

        self.A = [wCurMapTileset]
        # 	ld [wUnusedCurMapTilesetCopy], a

        self.A = [wCurMap]
        # self.SwitchToMapRomBank()
        self.A = [wCurMapTileset]
        self.B = self.A
        # 	res BIT_NO_PREVIOUS_MAP, a

        # 	ld [wCurMapTileset], a

        # 	ldh [hPreviousTileset], a

        # 	bit BIT_NO_PREVIOUS_MAP, b

        # 	ret nz

        self.HL = MapHeaderPointers
        self.A = [wCurMap]
        # 	sla a

        # Jump to nc, .noCarry1
        self.H = (self.H + 1) & 0xFF
        # .noCarry1

        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry2
        self.H = (self.H + 1) & 0xFF
        # .noCarry2

        self.A = [hli]
        self.H = [hl]
        self.L = self.A  #  hl = base of map header
        self.DE = wCurMapHeader
        self.C = wCurMapHeaderEnd - wCurMapHeader
        # .copyFixedHeaderLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .copyFixedHeaderLoop
        # ; initialize all the connected maps to disabled at first, before loading the actual values

        self.A = 0xff
        # 	ld [wNorthConnectedMap], a

        # 	ld [wSouthConnectedMap], a

        # 	ld [wWestConnectedMap], a

        # 	ld [wEastConnectedMap], a

        # ; copy connection data (if any) to WRAM

        self.A = [wCurMapConnections]
        self.B = self.A
        # .checkNorth

        # 	bit NORTH_F, b

        # Jump to z, .checkSouth
        self.DE = wNorthConnectionHeader
        # self.CopyMapConnectionHeader()
        # .checkSouth

        # 	bit SOUTH_F, b

        # Jump to z, .checkWest
        self.DE = wSouthConnectionHeader
        # self.CopyMapConnectionHeader()
        # .checkWest

        # 	bit WEST_F, b

        # Jump to z, .checkEast
        self.DE = wWestConnectionHeader
        # self.CopyMapConnectionHeader()
        # .checkEast

        # 	bit EAST_F, b

        # Jump to z, .getObjectDataPointer
        self.DE = wEastConnectionHeader
        # self.CopyMapConnectionHeader()
        # .getObjectDataPointer

        self.A = [hli]
        # 	ld [wObjectDataPointerTemp], a

        self.A = [hli]
        # 	ld [wObjectDataPointerTemp + 1], a

        # Stack operation: push hl
        self.A = [wObjectDataPointerTemp]
        self.L = self.A
        self.A = [wObjectDataPointerTemp + 1]
        self.H = self.A  #  hl = base of object data
        self.DE = wMapBackgroundTile
        self.A = [hli]
        # 	ld [de], a

        # .loadWarpData

        self.A = [hli]
        # 	ld [wNumberOfWarps], a

        self.A = self.A & self.A
        # Jump to z, .loadSignData
        self.C = self.A
        self.DE = wWarpEntries
        # .warpLoop ; one warp per loop iteration

        self.B = 4
        # .warpInnerLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .warpInnerLoop
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .warpLoop
        # .loadSignData

        self.A = [hli]  #  number of signs
        # 	ld [wNumSigns], a

        self.A = self.A & self.A  #  are there any signs?
        # Jump to z, .loadSpriteData  #  if not, skip this
        self.C = self.A
        self.DE = wSignTextIDs
        self.A = self.D
        # 	ldh [hSignCoordPointer], a

        self.A = self.E
        # 	ldh [hSignCoordPointer + 1], a

        self.DE = wSignCoords
        # .signLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: push de
        # 	ldh a, [hSignCoordPointer]

        self.D = self.A
        # 	ldh a, [hSignCoordPointer + 1]

        self.E = self.A
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = self.D
        # 	ldh [hSignCoordPointer], a

        self.A = self.E
        # 	ldh [hSignCoordPointer + 1], a

        # Stack operation: pop de
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .signLoop
        # .loadSpriteData

        self.A = [wStatusFlags4]
        # 	bit BIT_BATTLE_OVER_OR_BLACKOUT, a

        # Jump to nz, .finishUp  #  if so, skip this because battles don't destroy this data
        self.A = [hli]
        # 	ld [wNumSprites], a ; save the number of sprites

        # Stack operation: push hl
        # ; zero out sprite state data for sprites 01-15

        self.HL = wSprite01StateData1
        self.DE = wSprite01StateData2
        self.A = 0
        self.B = 0xf0
        # .zeroSpriteDataLoop

        # 	ld [hli], a

        # 	ld [de], a

        self.E = (self.E + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .zeroSpriteDataLoop
        # ; disable SPRITESTATEDATA1_IMAGEINDEX (set to $ff) for sprites 01-15

        self.HL = wSprite01StateData1ImageIndex
        self.DE = 0x10
        self.C = 0x0f
        # .disableSpriteEntriesLoop

        # 	ld [hl], $ff

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .disableSpriteEntriesLoop
        # Stack operation: pop hl
        self.DE = wSprite01StateData1
        self.A = [wNumSprites]  #  number of sprites
        self.A = self.A & self.A  #  are there any sprites?
        # Jump to z, .finishUp  #  if there are no sprites, skip the rest
        self.B = self.A
        self.C = 0x00
        # .loadSpriteLoop

        self.A = [hli]
        # 	ld [de], a ; x#SPRITESTATEDATA1_PICTUREID

        self.D = (self.D + 1) & 0xFF
        self.A = 0x04
        # 	add e

        self.E = self.A
        self.A = [hli]
        # 	ld [de], a ; x#SPRITESTATEDATA2_MAPY

        self.E = (self.E + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a ; x#SPRITESTATEDATA2_MAPX

        self.E = (self.E + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a ; x#SPRITESTATEDATA2_MOVEMENTBYTE1

        self.A = [hli]
        # 	ldh [hLoadSpriteTemp1], a ; save movement byte 2

        self.A = [hli]
        # 	ldh [hLoadSpriteTemp2], a ; save text ID and flags byte

        # Stack operation: push bc
        # Stack operation: push hl
        self.B = 0x00
        self.HL = wMapSpriteData
        self.HL = (self.HL + BC) & 0xFF
        # 	ldh a, [hLoadSpriteTemp1]

        # 	ld [hli], a ; store movement byte 2 in byte 0 of sprite entry

        # 	ldh a, [hLoadSpriteTemp2]

        # 	ld [hl], a ; this appears pointless, since the value is overwritten immediately after

        # 	ldh a, [hLoadSpriteTemp2]

        # 	ldh [hLoadSpriteTemp1], a

        self.A = self.A & $3F
        # 	ld [hl], a ; store text ID in byte 1 of sprite entry

        # Stack operation: pop hl
        # 	ldh a, [hLoadSpriteTemp1]

        # 	bit BIT_TRAINER, a

        # Jump to nz, .trainerSprite
        # 	bit BIT_ITEM, a

        # Jump to nz, .itemBallSprite
        # Jump to .regularSprite
        # .trainerSprite

        self.A = [hli]
        # 	ldh [hLoadSpriteTemp1], a ; save trainer class

        self.A = [hli]
        # 	ldh [hLoadSpriteTemp2], a ; save trainer number (within class)

        # Stack operation: push hl
        self.HL = wMapSpriteExtraData
        self.HL = (self.HL + BC) & 0xFF
        # 	ldh a, [hLoadSpriteTemp1]

        # 	ld [hli], a ; store trainer class in byte 0 of the entry

        # 	ldh a, [hLoadSpriteTemp2]

        # 	ld [hl], a ; store trainer number in byte 1 of the entry

        # Stack operation: pop hl
        # Jump to .nextSprite
        # .itemBallSprite

        self.A = [hli]
        # 	ldh [hLoadSpriteTemp1], a ; save item number

        # Stack operation: push hl
        self.HL = wMapSpriteExtraData
        self.HL = (self.HL + BC) & 0xFF
        # 	ldh a, [hLoadSpriteTemp1]

        # 	ld [hli], a ; store item number in byte 0 of the entry

        self.A = 0
        # 	ld [hl], a ; zero byte 1, since it is not used

        # Stack operation: pop hl
        # Jump to .nextSprite
        # .regularSprite

        # Stack operation: push hl
        self.HL = wMapSpriteExtraData
        self.HL = (self.HL + BC) & 0xFF
        # ; zero both bytes, since regular sprites don't use this extra space

        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], a

        # Stack operation: pop hl
        # .nextSprite

        # Stack operation: pop bc
        self.D = (self.D - 1) & 0xFF
        self.A = 0x0a
        # 	add e

        self.E = self.A
        self.C = (self.C + 1) & 0xFF
        self.C = (self.C + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loadSpriteLoop
        # .finishUp

        # 	predef LoadTilesetHeader

        # 	callfar LoadWildData

        # Stack operation: pop hl  #  restore hl from before going to the warp/sign/sprite data (this value was saved for seemingly no purpose)
        self.A = [wCurMapHeight]  #  map height in 4x4 tile blocks
        # 	add a ; double it

        # 	ld [wCurrentMapHeight2], a ; store map height in 2x2 tile blocks

        self.A = [wCurMapWidth]  #  map width in 4x4 tile blocks
        # 	add a ; double it

        # 	ld [wCurrentMapWidth2], a ; map width in 2x2 tile blocks

        self.A = [wCurMap]
        self.C = self.A
        self.B = 0x00
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = BANK(MapSongBanks)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.HL = MapSongBanks
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        # 	ld [wMapMusicSoundID], a ; music 1

        self.A = [hl]
        # 	ld [wMapMusicROMBank], a ; music 2

        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # ; function to copy map connection data from ROM to WRAM

        # ; Input: hl = source, de = destination

        # LABEL: CopyMapConnectionHeader:
        self.C = 0x0b
        # .loop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # ; function to load map data

        # LABEL: LoadMapData:
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        # self.DisableLCD()
        self.A = 0x98
        # 	ld [wMapViewVRAMPointer + 1], a

        self.A = 0
        # 	ld [wMapViewVRAMPointer], a

        # 	ldh [hSCY], a

        # 	ldh [hSCX], a

        # 	ld [wWalkCounter], a

        # 	ld [wUnusedCurMapTilesetCopy], a

        # 	ld [wWalkBikeSurfStateCopy], a

        # 	ld [wSpriteSetID], a

        # self.LoadTextBoxTilePatterns()
        # self.LoadMapHeader()
        # 	farcall InitMapSprites ; load tile pattern data for sprites

        # self.LoadTileBlockMap()
        # self.LoadTilesetTilePatternData()
        # self.LoadCurrentMapView()
        # ; copy current map view to VRAM

        # 	hlcoord 0, 0

        self.DE = vBGMap0
        self.B = SCREEN_HEIGHT
        # .vramCopyLoop

        self.C = 0xSCREEN_WIDT
        # .vramCopyInnerLoop

        self.A = [hli]
        # 	ld [de], a

        self.E = (self.E + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .vramCopyInnerLoop
        self.A = 0xTILEMAP_WIDTH - SCREEN_WIDT
        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .vramCopyLoop
        self.A = 0x01
        # 	ld [wUpdateSpritesEnabled], a

        # self.EnableLCD()
        self.B = SET_PAL_OVERWORLD
        # self.RunPaletteCommand()
        # self.LoadPlayerSpriteGraphics()
        self.A = [wStatusFlags6]
        self.A = self.A & (1 << BIT_FLY_WARP) | (1 << BIT_DUNGEON_WARP)
        # Jump to nz, .restoreRomBank
        self.A = [wStatusFlags7]
        # 	bit BIT_NO_MAP_MUSIC, a

        # Jump to nz, .restoreRomBank
        # self.UpdateMusic6Times()
        # self.PlayDefaultMusicFadeOutCurrent()
        # .restoreRomBank

        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # ; function to switch to the ROM bank that a map is stored in

        # ; Input: a = map number

        # LABEL: SwitchToMapRomBank:
        # Stack operation: push hl
        # Stack operation: push bc
        self.C = self.A
        self.B = 0x00
        self.A = BANK(MapHeaderBanks)
        # self.BankswitchHome()
        self.HL = MapHeaderBanks
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ldh [hMapROMBank], a

        # self.BankswitchBack()
        # 	ldh a, [hMapROMBank]

        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Stack operation: pop bc
        # Stack operation: pop hl
        return
        # 

        # LABEL: IgnoreInputForHalfSecond
        self.A = 30
        # 	ld [wIgnoreInputCounter], a

        self.HL = wStatusFlags5
        self.A = [hl]
        self.A = self.A | (1 << BIT_DISABLE_JOYPAD) | (1 << BIT_UNKNOWN_5_2) | (1 << BIT_UNKNOWN_5_1)
        # 	ld [hl], a ; set ignore input bit

        return
        # 

        # LABEL: ResetUsingStrengthOutOfBattleBit
        self.HL = wStatusFlags1
        # 	res BIT_STRENGTH_ACTIVE, [hl]

        return
        # 

        # LABEL: ForceBikeOrSurf:
        self.B = BANK(RedSprite)
        self.HL = LoadPlayerSpriteGraphics  #  in bank 0
        # self.Bankswitch()
        # Jump to PlayDefaultMusic  #  update map/player state?
        # 

        # LABEL: CheckForUserInterruption:
        # ; Return carry if Up+Select+B, Start or A are pressed in c frames.

        # ; Used only in the intro and title screen.

        # self.DelayFrame()
        # 

        # Stack operation: push bc
        # self.JoypadLowSensitivity()
        # Stack operation: pop bc
        # 

        # 	ldh a, [hJoyHeld]

        # Compare A with PAD_UP + PAD_SELECT + PAD_B
        # Jump to z, .input
        # 

        # 	ldh a, [hJoy5]

        # IF DEF(_DEBUG)

        self.A = self.A & PAD_START | PAD_SELECT | PAD_A
        # ELSE

        self.A = self.A & PAD_START | PAD_A
        # ENDC

        # Jump to nz, .input
        # 

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, CheckForUserInterruption
        # 

        self.A = self.A & self.A
        return
        # 

        # .input

        # 	scf

        return
        # 

        # ; function to load position data for destination warp when switching maps

        # ; INPUT:

        # ; a = ID of destination warp within destination map

        # LABEL: LoadDestinationWarpPosition:
        self.B = self.A
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = [wPredefParentBank]
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.A = self.B
        # 	add a

        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.BC = 4
        self.DE = wCurrentTileBlockMapViewPointer
        # self.CopyData()
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return

