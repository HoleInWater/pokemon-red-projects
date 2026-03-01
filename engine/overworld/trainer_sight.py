class Z80_engine_overworld_trainer_sight:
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
        # LABEL: _GetSpritePosition1:
        self.HL = wSpriteStateData1
        self.DE = SPRITESTATEDATA1_YPIXELS
        self.A = [wSpriteIndex]
        # 	ldh [hSpriteIndex], a

        # self.GetSpriteDataPointer()
        self.A = [hli]  #  x#SPRITESTATEDATA1_YPIXELS
        # 	ldh [hSpriteScreenYCoord], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_XPIXELS
        # 	ldh [hSpriteScreenXCoord], a

        self.DE = wSpritePlayerStateData2MapY - wSpritePlayerStateData1XPixels
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]  #  x#SPRITESTATEDATA2_MAPY
        # 	ldh [hSpriteMapYCoord], a

        self.A = [hl]  #  x#SPRITESTATEDATA2_MAPX
        # 	ldh [hSpriteMapXCoord], a

        return
        # 

        # LABEL: _GetSpritePosition2:
        self.HL = wSpriteStateData1
        self.DE = SPRITESTATEDATA1_YPIXELS
        self.A = [wSpriteIndex]
        # 	ldh [hSpriteIndex], a

        # self.GetSpriteDataPointer()
        self.A = [hli]  #  x#SPRITESTATEDATA1_YPIXELS
        # 	ld [wSavedSpriteScreenY], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_XPIXELS
        # 	ld [wSavedSpriteScreenX], a

        self.DE = wSpritePlayerStateData2MapY - wSpritePlayerStateData1XPixels
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]  #  x#SPRITESTATEDATA2_MAPY
        # 	ld [wSavedSpriteMapY], a

        self.A = [hl]  #  x#SPRITESTATEDATA2_MAPX
        # 	ld [wSavedSpriteMapX], a

        return
        # 

        # LABEL: _SetSpritePosition1:
        self.HL = wSpriteStateData1
        self.DE = SPRITESTATEDATA1_YPIXELS
        self.A = [wSpriteIndex]
        # 	ldh [hSpriteIndex], a

        # self.GetSpriteDataPointer()
        # 	ldh a, [hSpriteScreenYCoord] ; x#SPRITESTATEDATA1_YPIXELS

        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        # 	ldh a, [hSpriteScreenXCoord] ; x#SPRITESTATEDATA1_XPIXELS

        # 	ld [hl], a

        self.DE = wSpritePlayerStateData2MapY - wSpritePlayerStateData1XPixels
        self.HL = (self.HL + DE) & 0xFF
        # 	ldh a, [hSpriteMapYCoord] ; x#SPRITESTATEDATA2_MAPY

        # 	ld [hli], a

        # 	ldh a, [hSpriteMapXCoord] ; x#SPRITESTATEDATA2_MAPX

        # 	ld [hl], a

        return
        # 

        # LABEL: _SetSpritePosition2:
        self.HL = wSpriteStateData1
        self.DE = SPRITESTATEDATA1_YPIXELS
        self.A = [wSpriteIndex]
        # 	ldh [hSpriteIndex], a

        # self.GetSpriteDataPointer()
        self.A = [wSavedSpriteScreenY]
        # 	ld [hli], a ; x#SPRITESTATEDATA1_YPIXELS

        self.HL = (self.HL + 1) & 0xFF
        self.A = [wSavedSpriteScreenX]
        # 	ld [hl], a ; x#SPRITESTATEDATA1_XPIXELS

        self.DE = wSpritePlayerStateData2MapY - wSpritePlayerStateData1XPixels
        self.HL = (self.HL + DE) & 0xFF
        self.A = [wSavedSpriteMapY]
        # 	ld [hli], a ; x#SPRITESTATEDATA2_MAPY

        self.A = [wSavedSpriteMapX]
        # 	ld [hl], a ; x#SPRITESTATEDATA2_MAPX

        return
        # 

        # LABEL: TrainerWalkUpToPlayer:
        self.A = [wSpriteIndex]
        # 	swap a

        # 	ld [wTrainerSpriteOffset], a

        # self.ReadTrainerScreenPosition()
        self.A = [wTrainerFacingDirection]
        self.A = self.A & self.A  #  SPRITE_FACING_DOWN
        # Jump to z, .facingDown
        # Compare A with SPRITE_FACING_UP
        # Jump to z, .facingUp
        # Compare A with SPRITE_FACING_LEFT
        # Jump to z, .facingLeft
        # Jump to .facingRight
        # .facingDown

        self.A = [wTrainerScreenY]
        self.B = self.A
        self.A = 0x3c  #  (fixed) player screen Y pos
        # self.CalcDifference()
        # Compare A with $10  #  trainer is right above player
        # 	ret z

        # 	swap a

        self.A = (self.A - 1) & 0xFF
        self.C = self.A  #  bc = steps yet to go to reach player
        self.A = 0  #  NPC_MOVEMENT_DOWN
        self.B = self.A
        # Jump to .writeWalkScript
        # .facingUp

        self.A = [wTrainerScreenY]
        self.B = self.A
        self.A = 0x3c  #  (fixed) player screen Y pos
        # self.CalcDifference()
        # Compare A with $10  #  trainer is right below player
        # 	ret z

        # 	swap a

        self.A = (self.A - 1) & 0xFF
        self.C = self.A  #  bc = steps yet to go to reach player
        self.B = 0x0
        self.A = NPC_MOVEMENT_UP
        # Jump to .writeWalkScript
        # .facingRight

        self.A = [wTrainerScreenX]
        self.B = self.A
        self.A = 0x40  #  (fixed) player screen X pos
        # self.CalcDifference()
        # Compare A with $10  #  trainer is directly left of player
        # 	ret z

        # 	swap a

        self.A = (self.A - 1) & 0xFF
        self.C = self.A  #  bc = steps yet to go to reach player
        self.B = 0x0
        self.A = NPC_MOVEMENT_RIGHT
        # Jump to .writeWalkScript
        # .facingLeft

        self.A = [wTrainerScreenX]
        self.B = self.A
        self.A = 0x40  #  (fixed) player screen X pos
        # self.CalcDifference()
        # Compare A with $10  #  trainer is directly right of player
        # 	ret z

        # 	swap a

        self.A = (self.A - 1) & 0xFF
        self.C = self.A  #  bc = steps yet to go to reach player
        self.B = 0x0
        self.A = NPC_MOVEMENT_LEFT
        # .writeWalkScript

        self.HL = wNPCMovementDirections2
        self.DE = wNPCMovementDirections2
        # self.FillMemory()  #  write the necessary steps to reach player
        # 	ld [hl], $ff        ; write end of list sentinel

        self.A = [wSpriteIndex]
        # 	ldh [hSpriteIndex], a

        # Jump to MoveSprite_
        # 

        # ; input: de = offset within sprite entry

        # ; output: hl = pointer to sprite data

        # LABEL: GetSpriteDataPointer
        # Stack operation: push de
        self.HL = (self.HL + DE) & 0xFF
        # 	ldh a, [hSpriteIndex]

        # 	swap a

        self.D = 0x0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: pop de
        return
        # 

        # ; tests if this trainer is in the right position to engage the player and do so if she is.

        # LABEL: TrainerEngage
        # Stack operation: push hl
        # Stack operation: push de
        self.A = [wTrainerSpriteOffset]
        # 	add SPRITESTATEDATA1_IMAGEINDEX

        self.D = 0x0
        self.E = self.A
        self.HL = wSpriteStateData1
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_IMAGEINDEX
        self.A = (self.A - $FF) & 0xFF
        # Jump to nz, .spriteOnScreen  #  test if sprite is on screen
        # Jump to .noEngage
        # .spriteOnScreen

        self.A = [wTrainerSpriteOffset]
        # 	add SPRITESTATEDATA1_FACINGDIRECTION

        self.D = 0x0
        self.E = self.A
        self.HL = wSpriteStateData1
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_FACINGDIRECTION
        # 	ld [wTrainerFacingDirection], a

        # self.ReadTrainerScreenPosition()
        self.A = [wTrainerScreenY]  #  sprite screen Y pos
        self.B = self.A
        self.A = 0x3c
        # Compare A with b
        # Jump to z, .linedUpY
        self.A = [wTrainerScreenX]  #  sprite screen X pos
        self.B = self.A
        self.A = 0x40
        # Compare A with b
        # Jump to z, .linedUpX
        self.A = 0
        # Jump to .noEngage
        # .linedUpY

        self.A = [wTrainerScreenX]  #  sprite screen X pos
        self.B = self.A
        self.A = 0x40  #  (fixed) player X position
        # self.CalcDifference()  #  calc distance
        # Jump to z, .noEngage  #  exact same position as player
        # self.CheckSpriteCanSeePlayer()
        # Jump to c, .engage
        self.A = 0
        # Jump to .noEngage
        # .linedUpX

        self.A = [wTrainerScreenY]  #  sprite screen Y pos
        self.B = self.A
        self.A = 0x3c  #  (fixed) player Y position
        # self.CalcDifference()  #  calc distance
        # Jump to z, .noEngage  #  exact same position as player
        # self.CheckSpriteCanSeePlayer()
        # Jump to c, .engage
        self.A = 0
        # Jump to .noEngage
        # .engage

        # self.CheckPlayerIsInFrontOfSprite()
        self.A = [wTrainerSpriteOffset]
        self.A = self.A & self.A
        # Jump to z, .noEngage
        self.HL = wMiscFlags
        # 	set BIT_SEEN_BY_TRAINER, [hl]

        # self.EngageMapTrainer()
        self.A = 0xff
        # .noEngage

        # 	ld [wTrainerSpriteOffset], a

        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # ; reads trainer's Y position to wTrainerScreenY and X position to wTrainerScreenX

        # LABEL: ReadTrainerScreenPosition
        self.A = [wTrainerSpriteOffset]
        # 	add SPRITESTATEDATA1_YPIXELS

        self.D = 0x0
        self.E = self.A
        self.HL = wSpriteStateData1
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_YPIXELS
        # 	ld [wTrainerScreenY], a

        self.A = [wTrainerSpriteOffset]
        # 	add SPRITESTATEDATA1_XPIXELS

        self.D = 0x0
        self.E = self.A
        self.HL = wSpriteStateData1
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_XPIXELS
        # 	ld [wTrainerScreenX], a

        return
        # 

        # ; checks if the sprite is properly lined up with the player with respect to the direction it's looking. Also checks the distance between player and sprite

        # ; note that this does not necessarily mean the sprite is seeing the player, he could be behind it's back

        # ; a: distance player to sprite

        # LABEL: CheckSpriteCanSeePlayer
        self.B = self.A
        self.A = [wTrainerEngageDistance]  #  how far the trainer can see
        # Compare A with b
        # Jump to nc, .checkIfLinedUp
        # Jump to .notInLine  #  player too far away
        # .checkIfLinedUp

        self.A = [wTrainerFacingDirection]  #  sprite facing direction
        # Compare A with SPRITE_FACING_DOWN
        # Jump to z, .checkXCoord
        # Compare A with SPRITE_FACING_UP
        # Jump to z, .checkXCoord
        # Compare A with SPRITE_FACING_LEFT
        # Jump to z, .checkYCoord
        # Compare A with SPRITE_FACING_RIGHT
        # Jump to z, .checkYCoord
        # Jump to .notInLine
        # .checkXCoord

        self.A = [wTrainerScreenX]  #  sprite screen X position
        self.B = self.A
        # Compare A with $40
        # Jump to z, .inLine
        # Jump to .notInLine
        # .checkYCoord

        self.A = [wTrainerScreenY]  #  sprite screen Y position
        self.B = self.A
        # Compare A with $3c
        # Jump to nz, .notInLine
        # .inLine

        # 	scf

        return
        # .notInLine

        self.A = self.A & self.A
        return
        # 

        # ; tests if the player is in front of the sprite (rather than behind it)

        # LABEL: CheckPlayerIsInFrontOfSprite
        self.A = [wCurMap]
        # Compare A with POWER_PLANT
        # Jump to z, .engage  #  bypass this for power plant to get voltorb fake items to work
        self.A = [wTrainerSpriteOffset]
        # 	add SPRITESTATEDATA1_YPIXELS

        self.D = 0x0
        self.E = self.A
        self.HL = wSpriteStateData1
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_YPIXELS
        # Compare A with $fc
        # Jump to nz, .notOnTopmostTile  #  special case if sprite is on topmost tile (Y = $fc (-4)), make it come down a block
        self.A = 0xc
        # .notOnTopmostTile

        # 	ld [wTrainerScreenY], a

        self.A = [wTrainerSpriteOffset]
        # 	add SPRITESTATEDATA1_XPIXELS

        self.D = 0x0
        self.E = self.A
        self.HL = wSpriteStateData1
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]  #  x#SPRITESTATEDATA1_XPIXELS
        # 	ld [wTrainerScreenX], a

        self.A = [wTrainerFacingDirection]  #  facing direction
        # Compare A with SPRITE_FACING_DOWN
        # Jump to nz, .notFacingDown
        self.A = [wTrainerScreenY]  #  sprite screen Y pos
        # Compare A with $3c
        # Jump to c, .engage  #  sprite above player
        # Jump to .noEngage  #  sprite below player
        # .notFacingDown

        # Compare A with SPRITE_FACING_UP
        # Jump to nz, .notFacingUp
        self.A = [wTrainerScreenY]  #  sprite screen Y pos
        # Compare A with $3c
        # Jump to nc, .engage  #  sprite below player
        # Jump to .noEngage  #  sprite above player
        # .notFacingUp

        # Compare A with SPRITE_FACING_LEFT
        # Jump to nz, .notFacingLeft
        self.A = [wTrainerScreenX]  #  sprite screen X pos
        # Compare A with $40
        # Jump to nc, .engage  #  sprite right of player
        # Jump to .noEngage  #  sprite left of player
        # .notFacingLeft

        self.A = [wTrainerScreenX]  #  sprite screen X pos
        # Compare A with $40
        # Jump to nc, .noEngage  #  sprite right of player
        # .engage

        self.A = 0xff
        # Jump to .done
        # .noEngage

        self.A = 0
        # .done

        # 	ld [wTrainerSpriteOffset], a

        return

