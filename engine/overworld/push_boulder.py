class Z80_engine_overworld_push_boulder:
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
        # LABEL: TryPushingBoulder:
        self.A = [wStatusFlags1]
        # 	bit BIT_STRENGTH_ACTIVE, a

        # 	ret z

        self.A = [wMiscFlags]
        # 	bit BIT_BOULDER_DUST, a

        # 	ret nz

        self.A = 0
        # 	ldh [hSpriteIndex], a

        # self.IsSpriteInFrontOfPlayer()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wBoulderSpriteIndex], a

        self.A = self.A & self.A
        # Jump to z, ResetBoulderPushFlags
        self.HL = wSpritePlayerStateData1MovementStatus
        self.D = 0x0
        # 	ldh a, [hSpriteIndex]

        # 	swap a

        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        # 	res BIT_FACE_PLAYER, [hl]

        # self.GetSpriteMovementByte2Pointer()
        self.A = [hl]
        # Compare A with BOULDER_MOVEMENT_BYTE_2
        # Jump to nz, ResetBoulderPushFlags
        self.HL = wMiscFlags
        # 	bit BIT_TRIED_PUSH_BOULDER, [hl]

        # 	set BIT_TRIED_PUSH_BOULDER, [hl]

        # 	ret z ; the player must try pushing twice before the boulder will move

        # 	ldh a, [hJoyHeld]

        self.A = self.A & PAD_CTRL_PAD
        # 	ret z

        # 	predef CheckForCollisionWhenPushingBoulder

        self.A = [wTileInFrontOfBoulderAndBoulderCollisionResult]
        self.A = self.A & self.A  #  was there a collision?
        # Jump to nz, ResetBoulderPushFlags
        # 	ldh a, [hJoyHeld]

        self.B = self.A
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # Jump to z, .pushBoulderUp
        # Compare A with SPRITE_FACING_LEFT
        # Jump to z, .pushBoulderLeft
        # Compare A with SPRITE_FACING_RIGHT
        # Jump to z, .pushBoulderRight
        # .pushBoulderDown

        # 	bit B_PAD_DOWN, b

        # 	ret z

        self.DE = PushBoulderDownMovementData
        # Jump to .done
        # .pushBoulderUp

        # 	bit B_PAD_UP, b

        # 	ret z

        self.DE = PushBoulderUpMovementData
        # Jump to .done
        # .pushBoulderLeft

        # 	bit B_PAD_LEFT, b

        # 	ret z

        self.DE = PushBoulderLeftMovementData
        # Jump to .done
        # .pushBoulderRight

        # 	bit B_PAD_RIGHT, b

        # 	ret z

        self.DE = PushBoulderRightMovementData
        # .done

        # self.MoveSprite()
        self.A = SFX_PUSH_BOULDER
        # self.PlaySound()
        self.HL = wMiscFlags
        # 	set BIT_BOULDER_DUST, [hl]

        return
        # 

        # LABEL: PushBoulderUpMovementData
        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # LABEL: PushBoulderDownMovementData
        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: PushBoulderLeftMovementData
        # 	db NPC_MOVEMENT_LEFT

        # 	db -1 ; end

        # 

        # LABEL: PushBoulderRightMovementData
        # 	db NPC_MOVEMENT_RIGHT

        # 	db -1 ; end

        # 

        # LABEL: DoBoulderDustAnimation:
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        # 	callfar AnimateBoulderDust

        # self.DiscardButtonPresses()
        # 	ld [wJoyIgnore], a

        # self.ResetBoulderPushFlags()
        # 	set BIT_PUSHED_BOULDER, [hl]

        self.A = [wBoulderSpriteIndex]
        # 	ldh [hSpriteIndex], a

        # self.GetSpriteMovementByte2Pointer()
        # 	ld [hl], $10

        self.A = SFX_CUT
        # Jump to PlaySound
        # 

        # LABEL: ResetBoulderPushFlags
        self.HL = wMiscFlags
        # 	res BIT_BOULDER_DUST, [hl]

        # 	res BIT_TRIED_PUSH_BOULDER, [hl]

        return

