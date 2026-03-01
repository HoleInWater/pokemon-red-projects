class Z80_engine_overworld_auto_movement:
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
        # LABEL: PlayerStepOutFromDoor:
        self.HL = wStatusFlags5  #  should this be wMovementFlags?
        # 	res BIT_EXITING_DOOR, [hl]

        # self.IsPlayerStandingOnDoorTile()
        # Jump to nc, .notStandingOnDoor
        self.A = PAD_SELECT | PAD_START | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.HL = wMovementFlags
        # 	set BIT_EXITING_DOOR, [hl]

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = PAD_DOWN
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0
        # 	ld [wSpritePlayerStateData1ImageIndex], a

        # self.StartSimulatingJoypadStates()
        return
        # .notStandingOnDoor

        self.A = 0
        # 	ld [wUnusedOverrideSimulatedJoypadStatesIndex], a

        # 	ld [wSimulatedJoypadStatesIndex], a

        # 	ld [wSimulatedJoypadStatesEnd], a

        self.HL = wMovementFlags
        # 	res BIT_STANDING_ON_DOOR, [hl]

        # 	res BIT_EXITING_DOOR, [hl]

        self.HL = wStatusFlags5
        # 	res BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        return
        # 

        # LABEL: _EndNPCMovementScript:
        self.HL = wStatusFlags5
        # 	res BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.HL = wStatusFlags4
        # 	res BIT_INIT_SCRIPTED_MOVEMENT, [hl]

        self.HL = wMovementFlags
        # 	res BIT_STANDING_ON_DOOR, [hl]

        # 	res BIT_EXITING_DOOR, [hl]

        self.A = 0
        # 	ld [wNPCMovementScriptSpriteOffset], a

        # 	ld [wNPCMovementScriptPointerTableNum], a

        # 	ld [wNPCMovementScriptFunctionNum], a

        # 	ld [wUnusedOverrideSimulatedJoypadStatesIndex], a

        # 	ld [wSimulatedJoypadStatesIndex], a

        # 	ld [wSimulatedJoypadStatesEnd], a

        return
        # 

        # LABEL: PalletMovementScriptPointerTable:
        # 	dw PalletMovementScript_OakMoveLeft

        # 	dw PalletMovementScript_PlayerMoveLeft

        # 	dw PalletMovementScript_WaitAndWalkToLab

        # 	dw PalletMovementScript_WalkToLab

        # 	dw PalletMovementScript_Done

        # 

        # LABEL: PalletMovementScript_OakMoveLeft
        self.A = [wXCoord]
        self.A = (self.A - $A) & 0xFF
        # 	ld [wNumStepsToTake], a

        # Jump to z, .playerOnLeftTile
        # ; The player is on the right tile of the northern path out of Pallet Town and

        # ; Prof. Oak is below.

        # ; Make Prof. Oak step to the left.

        self.B = 0
        self.C = self.A
        self.HL = wNPCMovementDirections2
        self.A = NPC_MOVEMENT_LEFT
        # self.FillMemory()
        # 	ld [hl], $ff

        self.A = [wSpriteIndex]
        # 	ldh [hSpriteIndex], a

        self.DE = wNPCMovementDirections2
        # self.MoveSprite()
        self.A = 0x1
        # 	ld [wNPCMovementScriptFunctionNum], a

        # Jump to .done
        # ; The player is on the left tile of the northern path out of Pallet Town and

        # ; Prof. Oak is below.

        # ; Prof. Oak is already where he needs to be.

        # .playerOnLeftTile

        self.A = 0x3
        # 	ld [wNPCMovementScriptFunctionNum], a

        # .done

        self.HL = wStatusFlags7
        # 	set BIT_NO_MAP_MUSIC, [hl]

        self.A = PAD_SELECT | PAD_START | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        return
        # 

        # LABEL: PalletMovementScript_PlayerMoveLeft
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz ; return if Oak is still moving

        self.A = [wNumStepsToTake]
        # 	ld [wSimulatedJoypadStatesIndex], a

        # 	ldh [hNPCMovementDirections2Index], a

        # 	predef ConvertNPCMovementDirectionsToJoypadMasks

        # self.StartSimulatingJoypadStates()
        self.A = 0x2
        # 	ld [wNPCMovementScriptFunctionNum], a

        return
        # 

        # LABEL: PalletMovementScript_WaitAndWalkToLab
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A  #  is the player done moving left yet?
        # 	ret nz

        # 

        # LABEL: PalletMovementScript_WalkToLab
        self.A = 0
        # 	ld [wOverrideSimulatedJoypadStatesMask], a

        self.A = [wSpriteIndex]
        # 	swap a

        # 	ld [wNPCMovementScriptSpriteOffset], a

        self.A = 0
        # 	ld [wSpritePlayerStateData2MovementByte1], a

        self.HL = wSimulatedJoypadStatesEnd
        self.DE = RLEList_PlayerWalkToLab
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.HL = wNPCMovementDirections2
        self.DE = RLEList_ProfOakWalkToLab
        # self.DecodeRLEList()
        self.HL = wStatusFlags4
        # 	res BIT_INIT_SCRIPTED_MOVEMENT, [hl]

        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.A = 0x4
        # 	ld [wNPCMovementScriptFunctionNum], a

        return
        # 

        # LABEL: RLEList_ProfOakWalkToLab
        # 	db NPC_MOVEMENT_DOWN, 5

        # 	db NPC_MOVEMENT_LEFT, 1

        # 	db NPC_MOVEMENT_DOWN, 5

        # 	db NPC_MOVEMENT_RIGHT, 3

        # 	db NPC_MOVEMENT_UP, 1

        # 	db NPC_CHANGE_FACING, 1

        # 	db -1 ; end

        # 

        # LABEL: RLEList_PlayerWalkToLab
        # 	db PAD_UP, 2

        # 	db PAD_RIGHT, 3

        # 	db PAD_DOWN, 5

        # 	db PAD_LEFT, 1

        # 	db PAD_DOWN, 6

        # 	db -1 ; end

        # 

        # LABEL: PalletMovementScript_Done
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.A = HS_PALLET_TOWN_OAK
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.HL = wStatusFlags5
        # 	res BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.HL = wStatusFlags4
        # 	res BIT_INIT_SCRIPTED_MOVEMENT, [hl]

        # Jump to EndNPCMovementScript
        # 

        # LABEL: PewterMuseumGuyMovementScriptPointerTable:
        # 	dw PewterMovementScript_WalkToMuseum

        # 	dw PewterMovementScript_Done

        # 

        # LABEL: PewterMovementScript_WalkToMuseum
        self.A = BANK(Music_MuseumGuy)
        # 	ld [wAudioROMBank], a

        # 	ld [wAudioSavedROMBank], a

        self.A = MUSIC_MUSEUM_GUY
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.A = [wSpriteIndex]
        # 	swap a

        # 	ld [wNPCMovementScriptSpriteOffset], a

        # self.StartSimulatingJoypadStates()
        self.HL = wSimulatedJoypadStatesEnd
        self.DE = RLEList_PewterMuseumPlayer
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = 0
        # 	ld [wWhichPewterGuy], a

        # 	predef PewterGuys

        self.HL = wNPCMovementDirections2
        self.DE = RLEList_PewterMuseumGuy
        # self.DecodeRLEList()
        self.HL = wStatusFlags4
        # 	res BIT_INIT_SCRIPTED_MOVEMENT, [hl]

        self.A = 0x1
        # 	ld [wNPCMovementScriptFunctionNum], a

        return
        # 

        # LABEL: RLEList_PewterMuseumPlayer
        # 	db NO_INPUT, 1

        # 	db PAD_UP, 3

        # 	db PAD_LEFT, 13

        # 	db PAD_UP, 6

        # 	db -1 ; end

        # 

        # LABEL: RLEList_PewterMuseumGuy
        # 	db NPC_MOVEMENT_UP, 6

        # 	db NPC_MOVEMENT_LEFT, 13

        # 	db NPC_MOVEMENT_UP, 3

        # 	db NPC_MOVEMENT_LEFT, 1

        # 	db -1 ; end

        # 

        # LABEL: PewterMovementScript_Done
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.HL = wStatusFlags5
        # 	res BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.HL = wStatusFlags4
        # 	res BIT_INIT_SCRIPTED_MOVEMENT, [hl]

        # Jump to EndNPCMovementScript
        # 

        # LABEL: PewterGymGuyMovementScriptPointerTable:
        # 	dw PewterMovementScript_WalkToGym

        # 	dw PewterMovementScript_Done

        # 

        # LABEL: PewterMovementScript_WalkToGym
        self.A = BANK(Music_MuseumGuy)
        # 	ld [wAudioROMBank], a

        # 	ld [wAudioSavedROMBank], a

        self.A = MUSIC_MUSEUM_GUY
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.A = [wSpriteIndex]
        # 	swap a

        # 	ld [wNPCMovementScriptSpriteOffset], a

        self.A = 0
        # 	ld [wSpritePlayerStateData2MovementByte1], a

        self.HL = wSimulatedJoypadStatesEnd
        self.DE = RLEList_PewterGymPlayer
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = 1
        # 	ld [wWhichPewterGuy], a

        # 	predef PewterGuys

        self.HL = wNPCMovementDirections2
        self.DE = RLEList_PewterGymGuy
        # self.DecodeRLEList()
        self.HL = wStatusFlags4
        # 	res BIT_INIT_SCRIPTED_MOVEMENT, [hl]

        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.A = 0x1
        # 	ld [wNPCMovementScriptFunctionNum], a

        return
        # 

        # LABEL: RLEList_PewterGymPlayer
        # 	db NO_INPUT, 1

        # 	db PAD_RIGHT, 2

        # 	db PAD_DOWN, 5

        # 	db PAD_LEFT, 11

        # 	db PAD_UP, 5

        # 	db PAD_LEFT, 15

        # 	db -1 ; end

        # 

        # LABEL: RLEList_PewterGymGuy
        # 	db NPC_MOVEMENT_DOWN, 2

        # 	db NPC_MOVEMENT_LEFT, 15

        # 	db NPC_MOVEMENT_UP, 5

        # 	db NPC_MOVEMENT_LEFT, 11

        # 	db NPC_MOVEMENT_DOWN, 5

        # 	db NPC_MOVEMENT_RIGHT, 3

        # 	db -1 ; end

        # 

        # LABEL: SetEnemyTrainerToStayAndFaceAnyDirection:
        self.A = [wCurMap]
        # Compare A with POKEMON_TOWER_7F
        # 	ret z ; the Rockets on Pokemon Tower 7F leave after battling, so don't set them

        self.HL = RivalIDs
        self.A = [wEngagedTrainerClass]
        self.B = self.A
        # .loop

        self.A = [hli]
        # Compare A with -1
        # Jump to z, .notRival
        # Compare A with b
        # 	ret z ; the rival leaves after battling, so don't set him

        # Jump to .loop
        # .notRival

        self.A = [wSpriteIndex]
        # 	ldh [hSpriteIndex], a

        # Jump to SetSpriteMovementBytesToFF
        # 

        # LABEL: RivalIDs
        # 	db OPP_RIVAL1

        # 	db OPP_RIVAL2

        # 	db OPP_RIVAL3

        # 	db -1 ; end


