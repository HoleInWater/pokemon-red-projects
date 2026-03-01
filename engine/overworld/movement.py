class Z80_engine_overworld_movement:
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
        # DEF MAP_TILESET_SIZE EQU $60

        # 

        # LABEL: UpdatePlayerSprite
        self.A = [wSpritePlayerStateData2WalkAnimationCounter]
        self.A = self.A & self.A
        # Jump to z, .checkIfTextBoxInFrontOfSprite
        # Compare A with $ff
        # Jump to z, .disableSprite
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSpritePlayerStateData2WalkAnimationCounter], a

        # Jump to .disableSprite
        # ; check if a text box is in front of the sprite by checking if the lower left

        # ; background tile the sprite is standing on is greater than $5F, which is

        # ; the maximum number for map tiles

        # .checkIfTextBoxInFrontOfSprite

        # 	lda_coord 8, 9

        # 	ldh [hTilePlayerStandingOn], a

        # Compare A with MAP_TILESET_SIZE
        # Jump to c, .lowerLeftTileIsMapTile
        # .disableSprite

        self.A = 0xff
        # 	ld [wSpritePlayerStateData1ImageIndex], a

        return
        # .lowerLeftTileIsMapTile

        # self.DetectCollisionBetweenSprites()
        self.H = HIGH(wSpriteStateData1)
        self.A = [wWalkCounter]
        self.A = self.A & self.A
        # Jump to nz, .moving
        self.A = [wPlayerMovingDirection]
        # ; check if down

        # 	bit PLAYER_DIR_BIT_DOWN, a

        # Jump to z, .checkIfUp
        self.A = 0  #  ld a, SPRITE_FACING_DOWN
        # Jump to .next
        # .checkIfUp

        # 	bit PLAYER_DIR_BIT_UP, a

        # Jump to z, .checkIfLeft
        self.A = SPRITE_FACING_UP
        # Jump to .next
        # .checkIfLeft

        # 	bit PLAYER_DIR_BIT_LEFT, a

        # Jump to z, .checkIfRight
        self.A = SPRITE_FACING_LEFT
        # Jump to .next
        # .checkIfRight

        # 	bit PLAYER_DIR_BIT_RIGHT, a

        # Jump to z, .notMoving
        self.A = SPRITE_FACING_RIGHT
        # Jump to .next
        # .notMoving

        # ; zero the animation counters

        self.A = 0
        # 	ld [wSpritePlayerStateData1IntraAnimFrameCounter], a

        # 	ld [wSpritePlayerStateData1AnimFrameCounter], a

        # Jump to .calcImageIndex
        # .next

        # 	ld [wSpritePlayerStateData1FacingDirection], a

        self.A = [wFontLoaded]
        # 	bit BIT_FONT_LOADED, a

        # Jump to nz, .notMoving
        # .moving

        self.A = [wMovementFlags]
        # 	bit BIT_SPINNING, a

        # Jump to nz, .skipSpriteAnim
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $7

        self.L = self.A
        self.A = [hl]
        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a

        # Compare A with 4
        # Jump to nz, .calcImageIndex
        self.A = 0
        # 	ld [hl], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        self.A = (self.A + 1) & 0xFF
        self.A = self.A & $3
        # 	ld [hl], a

        # .calcImageIndex

        self.A = [wSpritePlayerStateData1AnimFrameCounter]
        self.B = self.A
        self.A = [wSpritePlayerStateData1FacingDirection]
        # 	add b

        # 	ld [wSpritePlayerStateData1ImageIndex], a

        # .skipSpriteAnim

        # ; If the player is standing on a grass tile, make the player's sprite have

        # ; lower priority than the background so that it's partially obscured by the

        # ; grass. Only the lower half of the sprite is permitted to have the priority

        # ; bit set by later logic.

        # 	ldh a, [hTilePlayerStandingOn]

        self.C = self.A
        self.A = [wGrassTile]
        # Compare A with c
        self.A = 0
        # Jump to nz, .next2
        self.A = OAM_PRIO
        # .next2

        # 	ld [wSpritePlayerStateData2GrassPriority], a

        return
        # 

        # LABEL: UnusedReadSpriteDataFunction
        # Stack operation: push bc
        # Stack operation: push af
        # 	ldh a, [hCurrentSpriteOffset]

        self.C = self.A
        # Stack operation: pop af
        # 	add c

        self.L = self.A
        # Stack operation: pop bc
        return
        # 

        # LABEL: UpdateNPCSprite
        # 	ldh a, [hCurrentSpriteOffset]

        # 	swap a

        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.HL = wMapSpriteData
        # 	add l

        self.L = self.A
        self.A = [hl]  #  read movement byte 2
        # 	ld [wCurSpriteMovement2], a

        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        self.L = self.A
        self.L = (self.L + 1) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_MOVEMENTSTATUS
        self.A = self.A & self.A
        # Jump to z, InitializeSpriteStatus
        # self.CheckSpriteAvailability()
        # 	ret c             ; don't do anything if sprite is invisible

        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        self.L = self.A
        self.L = (self.L + 1) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_MOVEMENTSTATUS
        # 	bit BIT_FACE_PLAYER, a

        # Jump to nz, MakeNPCFacePlayer
        self.B = self.A
        self.A = [wFontLoaded]
        # 	bit BIT_FONT_LOADED, a

        # Jump to nz, notYetMoving
        self.A = self.B
        # Compare A with $2
        # Jump to z, UpdateSpriteMovementDelay  #  [x#SPRITESTATEDATA1_MOVEMENTSTATUS] == 2
        # Compare A with $3
        # Jump to z, UpdateSpriteInWalkingAnimation  #  [x#SPRITESTATEDATA1_MOVEMENTSTATUS] == 3
        self.A = [wWalkCounter]
        self.A = self.A & self.A
        # 	ret nz           ; don't do anything yet if player is currently moving

        # self.InitializeSpriteScreenPosition()
        self.H = HIGH(wSpriteStateData2)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $6

        self.L = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA2_MOVEMENTBYTE1
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .randomMovement  #  value STAY
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .randomMovement  #  value WALK
        # ; scripted movement

        self.A = (self.A - 1) & 0xFF
        # 	ld [hl], a       ; increment movement byte 1 (movement data index)

        self.A = (self.A - 1) & 0xFF
        # Stack operation: push hl
        self.HL = wNPCNumScriptedSteps
        # 	dec [hl]         ; decrement wNPCNumScriptedSteps

        # Stack operation: pop hl
        self.DE = wNPCMovementDirections
        # self.LoadDEPlusA()  #  a = [wNPCMovementDirections + movement byte 1]
        # Compare A with NPC_CHANGE_FACING
        # Jump to z, ChangeFacingDirection
        # Compare A with STAY
        # Jump to nz, .next
        # ; reached end of wNPCMovementDirections list

        # 	ld [hl], a ; store $ff in movement byte 1, disabling scripted movement

        self.HL = wStatusFlags5
        # 	res BIT_SCRIPTED_NPC_MOVEMENT, [hl]

        self.A = 0
        # 	ld [wSimulatedJoypadStatesIndex], a

        # 	ld [wUnusedOverrideSimulatedJoypadStatesIndex], a

        return
        # .next

        # Compare A with WALK
        # Jump to nz, .determineDirection
        # ; current NPC movement data is WALK ($fe). this seems buggy

        # 	ld [hl], $1     ; set movement byte 1 to $1

        self.DE = wNPCMovementDirections
        # self.LoadDEPlusA()  #  a = [wNPCMovementDirections + $fe] (?)
        # Jump to .determineDirection
        # .randomMovement

        # self.GetTileSpriteStandsOn()
        # self.Random()
        # .determineDirection

        self.B = self.A
        self.A = [wCurSpriteMovement2]
        # Compare A with DOWN
        # Jump to z, .moveDown
        # Compare A with UP
        # Jump to z, .moveUp
        # Compare A with LEFT
        # Jump to z, .moveLeft
        # Compare A with RIGHT
        # Jump to z, .moveRight
        self.A = self.B
        # Compare A with NPC_MOVEMENT_UP  #  NPC_MOVEMENT_DOWN <= a < NPC_MOVEMENT_UP: down (or left)
        # Jump to nc, .notDown
        self.A = [wCurSpriteMovement2]
        # Compare A with LEFT_RIGHT
        # Jump to z, .moveLeft
        # .moveDown

        self.DE = 0x2*SCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF  #  move tile pointer two rows down
        # 	lb de, 1, 0

        # 	lb bc, 4, SPRITE_FACING_DOWN

        # Jump to TryWalking
        # .notDown

        # Compare A with NPC_MOVEMENT_LEFT  #  NPC_MOVEMENT_UP <= a < NPC_MOVEMENT_LEFT: up (or right)
        # Jump to nc, .notUp
        self.A = [wCurSpriteMovement2]
        # Compare A with LEFT_RIGHT
        # Jump to z, .moveRight
        # .moveUp

        self.DE = 0x-2*SCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF  #  move tile pointer two rows up
        # 	lb de, -1, 0

        # 	lb bc, 8, SPRITE_FACING_UP

        # Jump to TryWalking
        # .notUp

        # Compare A with NPC_MOVEMENT_RIGHT  #  NPC_MOVEMENT_LEFT <= a < NPC_MOVEMENT_RIGHT: left (or up)
        # Jump to nc, .notLeft
        self.A = [wCurSpriteMovement2]
        # Compare A with UP_DOWN
        # Jump to z, .moveUp
        # .moveLeft

        self.HL = (self.HL - 1) & 0xFF
        self.HL = (self.HL - 1) & 0xFF  #  move tile pointer two columns left
        # 	lb de, 0, -1

        # 	lb bc, 2, SPRITE_FACING_LEFT

        # Jump to TryWalking
        # .notLeft               ; NPC_MOVEMENT_RIGHT <= a: right (or down)

        self.A = [wCurSpriteMovement2]
        # Compare A with UP_DOWN
        # Jump to z, .moveDown
        # .moveRight

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF  #  move tile pointer two columns right
        # 	lb de, 0, 1

        # 	lb bc, 1, SPRITE_FACING_RIGHT

        # Jump to TryWalking
        # 

        # ; changes facing direction by zeroing the movement delta and calling TryWalking

        # LABEL: ChangeFacingDirection
        self.DE = 0x0
        # 	; fall through

        # 

        # ; b: direction (1,2,4 or 8)

        # ; c: new facing direction (0,4,8 or $c)

        # ; d: Y movement delta (-1, 0 or 1)

        # ; e: X movement delta (-1, 0 or 1)

        # ; hl: pointer to tile the sprite would walk onto

        # ; set carry on failure, clears carry on success

        # LABEL: TryWalking
        # Stack operation: push hl
        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $9

        self.L = self.A
        # 	ld [hl], c          ; x#SPRITESTATEDATA1_FACINGDIRECTION

        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $3

        self.L = self.A
        # 	ld [hl], d          ; x#SPRITESTATEDATA1_YSTEPVECTOR

        self.L = (self.L + 1) & 0xFF
        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], e          ; x#SPRITESTATEDATA1_XSTEPVECTOR

        # Stack operation: pop hl
        # Stack operation: push de
        self.C = [hl]  #  read tile to walk onto
        # self.CanWalkOntoTile()
        # Stack operation: pop de
        # 	ret c               ; cannot walk there (reinitialization of delay values already done)

        self.H = HIGH(wSpriteStateData2)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $4

        self.L = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA2_MAPY
        # 	add d

        # 	ld [hli], a         ; update Y position

        self.A = [hl]  #  x#SPRITESTATEDATA2_MAPX
        # 	add e

        # 	ld [hl], a          ; update X position

        # 	ldh a, [hCurrentSpriteOffset]

        self.L = self.A
        # 	ld [hl], $10        ; [x#SPRITESTATEDATA2_WALKANIMATIONCOUNTER] = 16

        self.H = (self.H - 1) & 0xFF
        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], $3         ; x#SPRITESTATEDATA1_MOVEMENTSTATUS

        # Jump to UpdateSpriteImage
        # 

        # ; update the walking animation parameters for a sprite that is currently walking

        # LABEL: UpdateSpriteInWalkingAnimation
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $7

        self.L = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA1_INTRAANIMFRAMECOUNTER
        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a                       ; [x#SPRITESTATEDATA1_INTRAANIMFRAMECOUNTER]++

        # Compare A with $4
        # Jump to nz, .noNextAnimationFrame
        self.A = 0
        # 	ld [hl], a                       ; [x#SPRITESTATEDATA1_INTRAANIMFRAMECOUNTER] = 0

        self.L = (self.L + 1) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_ANIMFRAMECOUNTER
        self.A = (self.A + 1) & 0xFF
        self.A = self.A & $3
        # 	ld [hl], a                       ; advance to next animation frame every 4 ticks (16 ticks total for one step)

        # .noNextAnimationFrame

        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $3

        self.L = self.A
        self.A = [hli]  #  x#SPRITESTATEDATA1_YSTEPVECTOR
        self.B = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA1_YPIXELS
        # 	add b

        # 	ld [hli], a                      ; update [x#SPRITESTATEDATA1_YPIXELS]

        self.A = [hli]  #  x#SPRITESTATEDATA1_XSTEPVECTOR
        self.B = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA1_XPIXELS
        # 	add b

        # 	ld [hl], a                       ; update [x#SPRITESTATEDATA1_XPIXELS]

        # 	ldh a, [hCurrentSpriteOffset]

        self.L = self.A
        self.H = (self.H + 1) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA2_WALKANIMATIONCOUNTER
        self.A = (self.A - 1) & 0xFF
        # 	ld [hl], a                       ; update walk animation counter

        # 	ret nz

        self.A = 0x6  #  walking finished, update state
        # 	add l

        self.L = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA2_MOVEMENTBYTE1
        # Compare A with WALK
        # Jump to nc, .initNextMovementCounter  #  values WALK or STAY
        # 	ldh a, [hCurrentSpriteOffset]

        self.A = (self.A + 1) & 0xFF
        self.L = self.A
        self.H = (self.H - 1) & 0xFF
        # 	ld [hl], $1                      ; [x#SPRITESTATEDATA1_MOVEMENTSTATUS] = 1 (movement status ready)

        return
        # .initNextMovementCounter

        # self.Random()
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $8

        self.L = self.A
        # 	ldh a, [hRandomAdd]

        self.A = self.A & $7F
        # 	ld [hl], a                       ; x#SPRITESTATEDATA2_MOVEMENTDELAY:

        # 	                                 ; set next movement delay to a random value in [0,$7f]

        # 	                                 ; note that value 0 actually makes the delay $100 (bug?)

        self.H = (self.H - 1) & 0xFF  #  HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        self.A = (self.A + 1) & 0xFF
        self.L = self.A
        # 	ld [hl], $2                      ; [x#SPRITESTATEDATA1_MOVEMENTSTATUS] = 2 (movement status)

        self.L = (self.L + 1) & 0xFF
        self.L = (self.L + 1) & 0xFF
        self.A = 0
        self.B = [hl]  #  x#SPRITESTATEDATA1_YSTEPVECTOR
        # 	ld [hli], a                      ; [x#SPRITESTATEDATA1_YSTEPVECTOR] = 0

        self.L = (self.L + 1) & 0xFF
        self.C = [hl]  #  x#SPRITESTATEDATA1_XSTEPVECTOR
        # 	ld [hl], a                       ; [x#SPRITESTATEDATA1_XSTEPVECTOR] = 0

        return
        # 

        # ; update [x#SPRITESTATEDATA2_MOVEMENTDELAY] for sprites in the delayed state (x#SPRITESTATEDATA1_MOVEMENTSTATUS)

        # LABEL: UpdateSpriteMovementDelay
        self.H = HIGH(wSpriteStateData2)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $6

        self.L = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA2_MOVEMENTBYTE1
        self.L = (self.L + 1) & 0xFF
        self.L = (self.L + 1) & 0xFF
        # Compare A with WALK
        # Jump to nc, .tickMoveCounter  #  values WALK or STAY
        # 	ld [hl], $0

        # Jump to .moving
        # .tickMoveCounter

        # 	dec [hl]                ; x#SPRITESTATEDATA2_MOVEMENTDELAY

        # Jump to nz, notYetMoving
        # .moving

        self.H = (self.H - 1) & 0xFF
        # 	ldh a, [hCurrentSpriteOffset]

        self.A = (self.A + 1) & 0xFF
        self.L = self.A
        # 	ld [hl], $1             ; [x#SPRITESTATEDATA1_MOVEMENTSTATUS] = 1 (mark as ready to move)

        # LABEL: notYetMoving
        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA1_ANIMFRAMECOUNTER

        self.L = self.A
        # 	ld [hl], $0             ; [x#SPRITESTATEDATA1_ANIMFRAMECOUNTER] = 0 (walk animation frame)

        # Jump to UpdateSpriteImage
        # 

        # LABEL: MakeNPCFacePlayer
        # ; Make an NPC face the player if the player has spoken to him or her.

        # 

        # ; Check if the behaviour of the NPC facing the player when spoken to is

        # ; disabled. This is only done when rubbing the S.S. Anne captain's back.

        self.A = [wStatusFlags3]
        # 	bit BIT_NO_NPC_FACE_PLAYER, a

        # Jump to nz, notYetMoving
        # 	res BIT_FACE_PLAYER, [hl]

        self.A = [wPlayerDirection]
        # 	bit PLAYER_DIR_BIT_UP, a

        # Jump to z, .notFacingDown
        self.C = SPRITE_FACING_DOWN
        # Jump to .facingDirectionDetermined
        # .notFacingDown

        # 	bit PLAYER_DIR_BIT_DOWN, a

        # Jump to z, .notFacingUp
        self.C = SPRITE_FACING_UP
        # Jump to .facingDirectionDetermined
        # .notFacingUp

        # 	bit PLAYER_DIR_BIT_LEFT, a

        # Jump to z, .notFacingRight
        self.C = SPRITE_FACING_RIGHT
        # Jump to .facingDirectionDetermined
        # .notFacingRight

        self.C = SPRITE_FACING_LEFT
        # .facingDirectionDetermined

        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $9

        self.L = self.A
        # 	ld [hl], c              ; [x#SPRITESTATEDATA1_FACINGDIRECTION]: set facing direction

        # Jump to notYetMoving
        # 

        # LABEL: InitializeSpriteStatus
        # 	ld [hl], $1   ; [x#SPRITESTATEDATA1_MOVEMENTSTATUS] = ready

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], $ff  ; [x#SPRITESTATEDATA1_IMAGEINDEX] = invisible/off screen

        self.H = (self.H + 1) & 0xFF  #  HIGH(wSpriteStateData2)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $2

        self.L = self.A
        self.A = 0x8
        # 	ld [hli], a   ; [x#SPRITESTATEDATA2_YDISPLACEMENT] = 8

        # 	ld [hl], a    ; [x#SPRITESTATEDATA2_XDISPLACEMENT] = 8

        return
        # 

        # ; calculates the sprite's screen position from its map position and the player position

        # LABEL: InitializeSpriteScreenPosition
        self.H = HIGH(wSpriteStateData2)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA2_MAPY

        self.L = self.A
        self.A = [wYCoord]
        self.B = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA2_MAPY
        self.A = (self.A - self.B) & 0xFF  #  relative to player position
        # 	swap a          ; * 16

        self.A = (self.A - $4) & 0xFF  #  - 4
        self.H = (self.H - 1) & 0xFF
        # 	ld [hli], a     ; [x#SPRITESTATEDATA1_YPIXELS]

        self.H = (self.H + 1) & 0xFF
        self.A = [wXCoord]
        self.B = self.A
        self.A = [hli]  #  x#SPRITESTATEDATA2_MAPX
        self.A = (self.A - self.B) & 0xFF  #  relative to player position
        # 	swap a          ; * 16

        self.H = (self.H - 1) & 0xFF
        # 	ld [hl], a      ; [x#SPRITESTATEDATA1_XPIXELS]

        return
        # 

        # ; tests if sprite is off screen or otherwise unable to do anything

        # LABEL: CheckSpriteAvailability
        # 	predef IsObjectHidden

        # 	ldh a, [hIsHiddenMissableObject]

        self.A = self.A & self.A
        # Jump to nz, .spriteInvisible
        self.H = HIGH(wSpriteStateData2)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA2_MOVEMENTBYTE1

        self.L = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA2_MOVEMENTBYTE1
        # Compare A with WALK
        # Jump to c, .skipXVisibilityTest  #  movement byte 1 < WALK (i.e. the sprite's movement is scripted)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA2_MAPY

        self.L = self.A
        self.B = [hl]  #  x#SPRITESTATEDATA2_MAPY
        self.A = [wYCoord]
        # Compare A with b
        # Jump to z, .skipYVisibilityTest
        # Jump to nc, .spriteInvisible  #  above screen region
        # 	add SCREEN_HEIGHT / 2 - 1

        # Compare A with b
        # Jump to c, .spriteInvisible  #  below screen region
        # .skipYVisibilityTest

        self.L = (self.L + 1) & 0xFF
        self.B = [hl]  #  x#SPRITESTATEDATA2_MAPX
        self.A = [wXCoord]
        # Compare A with b
        # Jump to z, .skipXVisibilityTest
        # Jump to nc, .spriteInvisible  #  left of screen region
        # 	add SCREEN_WIDTH / 2 - 1

        # Compare A with b
        # Jump to c, .spriteInvisible  #  right of screen region
        # .skipXVisibilityTest

        # ; make the sprite invisible if a text box is in front of it

        # ; $5F is the maximum number for map tiles

        # self.GetTileSpriteStandsOn()
        self.D = MAP_TILESET_SIZE
        self.A = [hli]
        # Compare A with d
        # Jump to nc, .spriteInvisible  #  standing on tile with ID >=MAP_TILESET_SIZE (bottom left tile)
        self.A = [hld]
        # Compare A with d
        # Jump to nc, .spriteInvisible  #  standing on tile with ID >=MAP_TILESET_SIZE (bottom right tile)
        self.BC = 0x-SCREEN_WIDT
        self.HL = (self.HL + BC) & 0xFF  #  go back one row of tiles
        self.A = [hli]
        # Compare A with d
        # Jump to nc, .spriteInvisible  #  standing on tile with ID >=MAP_TILESET_SIZE (top left tile)
        self.A = [hl]
        # Compare A with d
        # Jump to c, .spriteVisible  #  standing on tile with ID >=MAP_TILESET_SIZE (top right tile)
        # .spriteInvisible

        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA1_IMAGEINDEX

        self.L = self.A
        # 	ld [hl], $ff       ; x#SPRITESTATEDATA1_IMAGEINDEX

        # 	scf

        # Jump to .done
        # .spriteVisible

        self.C = self.A
        self.A = [wWalkCounter]
        self.A = self.A & self.A
        # Jump to nz, .done  #  if player is currently walking, we're done
        # self.UpdateSpriteImage()
        self.H = (self.H + 1) & 0xFF
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $7

        self.L = self.A
        self.A = [wGrassTile]
        # Compare A with c
        self.A = 0
        # Jump to nz, .notInGrass
        self.A = OAM_PRIO
        # .notInGrass

        # 	ld [hl], a       ; x#SPRITESTATEDATA2_GRASSPRIORITY

        self.A = self.A & self.A
        # .done

        return
        # 

        # LABEL: UpdateSpriteImage
        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $8

        self.L = self.A
        self.A = [hli]  #  x#SPRITESTATEDATA1_ANIMFRAMECOUNTER
        self.B = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA1_FACINGDIRECTION
        # 	add b

        self.B = self.A
        # 	ldh a, [hTilePlayerStandingOn]

        # 	add b

        self.B = self.A
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $2

        self.L = self.A
        # 	ld [hl], b         ; x#SPRITESTATEDATA1_IMAGEINDEX

        return
        # 

        # ; tests if sprite can walk the specified direction

        # ; b: direction (1,2,4 or 8)

        # ; c: ID of tile the sprite would walk onto

        # ; d: Y movement delta (-1, 0 or 1)

        # ; e: X movement delta (-1, 0 or 1)

        # ; set carry on failure, clears carry on success

        # LABEL: CanWalkOntoTile
        self.H = HIGH(wSpriteStateData2)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA2_MOVEMENTBYTE1

        self.L = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA2_MOVEMENTBYTE1
        # Compare A with WALK
        # Jump to nc, .notScripted  #  values WALK or STAY
        # ; always allow walking if the movement is scripted

        self.A = self.A & self.A
        return
        # .notScripted

        self.A = [wTilesetCollisionPtr]
        self.L = self.A
        self.A = [wTilesetCollisionPtr+1]
        self.H = self.A
        # .tilePassableLoop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .impassable
        # Compare A with c
        # Jump to nz, .tilePassableLoop
        self.H = HIGH(wSpriteStateData2)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $6

        self.L = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA2_MOVEMENTBYTE1
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .impassable  #  if $ff, no movement allowed (however, changing direction is)
        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA1_YPIXELS

        self.L = self.A
        self.A = [hli]  #  x#SPRITESTATEDATA1_YPIXELS
        # 	add $4             ; align to blocks (Y pos is always 4 pixels off)

        # 	add d              ; add Y delta

        # Compare A with $80  #  if value is >$80, the destination is off screen (either $81 or $FF underflow)
        # Jump to nc, .impassable  #  don't walk off screen
        self.L = (self.L + 1) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_XPIXELS
        # 	add e              ; add X delta

        # Compare A with $90  #  if value is >$90, the destination is off screen (either $91 or $FF underflow)
        # Jump to nc, .impassable  #  don't walk off screen
        # Stack operation: push de
        # Stack operation: push bc
        # self.DetectCollisionBetweenSprites()
        # Stack operation: pop bc
        # Stack operation: pop de
        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $c

        self.L = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA1_COLLISIONDATA (directions in which sprite collision would occur)
        self.A = self.A & self.B  #  check against chosen direction (1,2,4 or 8)
        # Jump to nz, .impassable  #  collision between sprites, don't go there
        self.H = HIGH(wSpriteStateData2)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA2_YDISPLACEMENT

        self.L = self.A
        self.A = [hli]  #  x#SPRITESTATEDATA2_YDISPLACEMENT (initialized at $8, keep track of where a sprite did go)
        # 	bit 7, d           ; check if going upwards (d == -1)

        # Jump to nz, .upwards
        # 	add d

        # 	; bug: these tests against $5 probably were supposed to prevent

        # 	; sprites from walking out too far, but this line makes sprites get

        # 	; stuck whenever they walked upwards 5 steps

        # 	; on the other hand, the amount a sprite can walk out to the

        # 	; right of bottom is not limited (until the counter overflows)

        # Compare A with $5
        # Jump to c, .impassable  #  if [x#SPRITESTATEDATA2_YDISPLACEMENT]+d < 5, don't go
        # Jump to .checkHorizontal
        # .upwards

        self.A = (self.A - $1) & 0xFF
        # Jump to c, .impassable  #  if [x#SPRITESTATEDATA2_YDISPLACEMENT] == 0, don't go
        # .checkHorizontal

        self.D = self.A
        self.A = [hl]  #  x#SPRITESTATEDATA2_XDISPLACEMENT (initialized at $8, keep track of where a sprite did go)
        # 	bit 7, e           ; check if going left (e == -1)

        # Jump to nz, .left
        # 	add e

        # Compare A with $5  #  compare, but no conditional jump like in the vertical check above (bug?)
        # Jump to .passable
        # .left

        self.A = (self.A - $1) & 0xFF
        # Jump to c, .impassable  #  if [x#SPRITESTATEDATA2_XDISPLACEMENT] == 0, don't go
        # .passable

        # 	ld [hld], a        ; update x#SPRITESTATEDATA2_XDISPLACEMENT

        # 	ld [hl], d         ; update x#SPRITESTATEDATA2_YDISPLACEMENT

        self.A = self.A & self.A  #  clear carry (marking success)
        return
        # .impassable

        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        self.A = (self.A + 1) & 0xFF
        self.L = self.A
        # 	ld [hl], $2        ; [x#SPRITESTATEDATA1_MOVEMENTSTATUS] = 2 (delayed)

        self.L = (self.L + 1) & 0xFF
        self.L = (self.L + 1) & 0xFF
        self.A = 0
        # 	ld [hli], a        ; [x#SPRITESTATEDATA1_YSTEPVECTOR] = 0

        self.L = (self.L + 1) & 0xFF
        # 	ld [hl], a         ; [x#SPRITESTATEDATA1_XSTEPVECTOR] = 0

        self.H = (self.H + 1) & 0xFF
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $8

        self.L = self.A
        # self.Random()
        # 	ldh a, [hRandomAdd]

        self.A = self.A & $7F
        # 	ld [hl], a         ; x#SPRITESTATEDATA2_MOVEMENTDELAY: set to a random value in [0,$7f] (again with delay $100 if value is 0)

        # 	scf                ; set carry (marking failure to walk)

        return
        # 

        # ; calculates the tile pointer pointing to the tile the current sprite stands on

        # ; this is always the lower left tile of the 2x2 tile blocks all sprites are snapped to

        # ; hl: output pointer

        # LABEL: GetTileSpriteStandsOn
        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA1_YPIXELS

        self.L = self.A
        self.A = [hli]  #  x#SPRITESTATEDATA1_YPIXELS
        # 	add $4          ; align to 2*2 tile blocks (Y position is always off 4 pixels to the top)

        self.A = self.A & $F0  #  in case object is currently moving
        # 	srl a           ; screen Y tile * 4

        self.C = self.A
        self.B = 0x0
        self.L = (self.L + 1) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_XPIXELS
        # 	srl a

        # 	srl a

        # 	srl a            ; screen X tile

        # 	add SCREEN_WIDTH ; screen X tile + 20

        self.D = 0x0
        self.E = self.A
        # 	hlcoord 0, 0

        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + DE) & 0xFF  #  wTileMap + 20*(screen Y tile + 1) + screen X tile
        return
        # 

        # ; loads [de+a] into a

        # LABEL: LoadDEPlusA
        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        self.A = [de]
        return
        # 

        # LABEL: DoScriptedNPCMovement
        # ; This is an alternative method of scripting an NPC's movement and is only used

        # ; a few times in the game. It is used when the NPC and player must walk together

        # ; in sync, such as when the player is following the NPC somewhere. An NPC can't

        # ; be moved in sync with the player using the other method.

        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_MOVEMENT_STATE, a

        # 	ret z

        self.HL = wStatusFlags4
        # 	bit BIT_INIT_SCRIPTED_MOVEMENT, [hl]

        # 	set BIT_INIT_SCRIPTED_MOVEMENT, [hl]

        # Jump to z, InitScriptedNPCMovement
        self.HL = wNPCMovementDirections2
        self.A = [wNPCMovementDirections2Index]
        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.A = [hl]
        # ; check if moving up

        # Compare A with NPC_MOVEMENT_UP
        # Jump to nz, .checkIfMovingDown
        # self.GetSpriteScreenYPointer()
        self.C = SPRITE_FACING_UP
        self.A = -2
        # Jump to .move
        # .checkIfMovingDown

        # Compare A with NPC_MOVEMENT_DOWN
        # Jump to nz, .checkIfMovingLeft
        # self.GetSpriteScreenYPointer()
        self.C = SPRITE_FACING_DOWN
        self.A = 2
        # Jump to .move
        # .checkIfMovingLeft

        # Compare A with NPC_MOVEMENT_LEFT
        # Jump to nz, .checkIfMovingRight
        # self.GetSpriteScreenXPointer()
        self.C = SPRITE_FACING_LEFT
        self.A = -2
        # Jump to .move
        # .checkIfMovingRight

        # Compare A with NPC_MOVEMENT_RIGHT
        # Jump to nz, .noMatch
        # self.GetSpriteScreenXPointer()
        self.C = SPRITE_FACING_RIGHT
        self.A = 2
        # Jump to .move
        # .noMatch

        # Compare A with $ff
        return
        # .move

        self.B = self.A
        self.A = [hl]
        # 	add b

        # 	ld [hl], a

        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $9

        self.L = self.A
        self.A = self.C
        # 	ld [hl], a ; facing direction

        # self.AnimScriptedNPCMovement()
        self.HL = wScriptedNPCWalkCounter
        # 	dec [hl]

        # 	ret nz

        self.A = 8
        # 	ld [wScriptedNPCWalkCounter], a

        self.HL = wNPCMovementDirections2Index
        # 	inc [hl]

        return
        # 

        # LABEL: InitScriptedNPCMovement
        self.A = 0
        # 	ld [wNPCMovementDirections2Index], a

        self.A = 8
        # 	ld [wScriptedNPCWalkCounter], a

        # Jump to AnimScriptedNPCMovement
        # 

        # LABEL: GetSpriteScreenYPointer
        self.A = SPRITESTATEDATA1_YPIXELS
        self.B = self.A
        # Jump to GetSpriteScreenXYPointerCommon
        # 

        # LABEL: GetSpriteScreenXPointer
        self.A = SPRITESTATEDATA1_XPIXELS
        self.B = self.A
        # 

        # LABEL: GetSpriteScreenXYPointerCommon
        self.HL = wSpriteStateData1
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add l

        # 	add b

        self.L = self.A
        return
        # 

        # LABEL: AnimScriptedNPCMovement
        self.HL = wSpriteStateData2
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA2_IMAGEBASEOFFSET

        self.L = self.A
        self.A = [hl]  #  VRAM slot
        self.A = (self.A - 1) & 0xFF
        # 	swap a

        self.B = self.A
        self.HL = wSpriteStateData1
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA1_FACINGDIRECTION

        self.L = self.A
        self.A = [hl]  #  facing direction
        # Compare A with SPRITE_FACING_DOWN
        # Jump to z, .anim
        # Compare A with SPRITE_FACING_UP
        # Jump to z, .anim
        # Compare A with SPRITE_FACING_LEFT
        # Jump to z, .anim
        # Compare A with SPRITE_FACING_RIGHT
        # Jump to z, .anim
        return
        # .anim

        # 	add b

        self.B = self.A
        # 	ldh [hSpriteVRAMSlotAndFacing], a

        # self.AdvanceScriptedNPCAnimFrameCounter()
        self.HL = wSpriteStateData1
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add SPRITESTATEDATA1_IMAGEINDEX

        self.L = self.A
        # 	ldh a, [hSpriteVRAMSlotAndFacing]

        self.B = self.A
        # 	ldh a, [hSpriteAnimFrameCounter]

        # 	add b

        # 	ld [hl], a

        return
        # 

        # LABEL: AdvanceScriptedNPCAnimFrameCounter
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add $7

        self.L = self.A
        self.A = [hl]  #  intra-animation frame counter
        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a

        # Compare A with 4
        # 	ret nz

        self.A = 0
        # 	ld [hl], a ; reset intra-animation frame counter

        self.L = (self.L + 1) & 0xFF
        self.A = [hl]  #  animation frame counter
        self.A = (self.A + 1) & 0xFF
        self.A = self.A & $3
        # 	ld [hl], a

        # 	ldh [hSpriteAnimFrameCounter], a

        return

