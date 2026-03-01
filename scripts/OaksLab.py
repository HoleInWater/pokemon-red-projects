class Z80_scripts_OaksLab:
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
        # LABEL: OaksLab_Script
        # 	CheckEvent EVENT_PALLET_AFTER_GETTING_POKEBALLS_2

        # self.nz, OaksLabLoadTextPointers2Script()
        self.A = 1 << BIT_NO_AUTO_TEXT_BOX
        # 	ld [wAutoTextBoxDrawingControl], a

        self.A = 0
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = OaksLab_ScriptPointers
        self.A = [wOaksLabCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: OaksLab_ScriptPointers
        # 	def_script_pointers

        # 	dw_const OaksLabDefaultScript,                   SCRIPT_OAKSLAB_DEFAULT

        # 	dw_const OaksLabOakEntersLabScript,              SCRIPT_OAKSLAB_OAK_ENTERS_LAB

        # 	dw_const OaksLabHideShowOaksScript,              SCRIPT_OAKSLAB_HIDE_SHOW_OAKS

        # 	dw_const OaksLabPlayerEntersLabScript,           SCRIPT_OAKSLAB_PLAYER_ENTERS_LAB

        # 	dw_const OaksLabFollowedOakScript,               SCRIPT_OAKSLAB_FOLLOWED_OAK

        # 	dw_const OaksLabOakChooseMonSpeechScript,        SCRIPT_OAKSLAB_OAK_CHOOSE_MON_SPEECH

        # 	dw_const OaksLabPlayerDontGoAwayScript,          SCRIPT_OAKSLAB_PLAYER_DONT_GO_AWAY_SCRIPT

        # 	dw_const OaksLabPlayerForcedToWalkBackScript,    SCRIPT_OAKSLAB_PLAYER_FORCED_TO_WALK_BACK_SCRIPT

        # 	dw_const OaksLabChoseStarterScript,              SCRIPT_OAKSLAB_CHOSE_STARTER_SCRIPT

        # 	dw_const OaksLabRivalChoosesStarterScript,       SCRIPT_OAKSLAB_RIVAL_CHOOSES_STARTER

        # 	dw_const OaksLabRivalChallengesPlayerScript,     SCRIPT_OAKSLAB_RIVAL_CHALLENGES_PLAYER

        # 	dw_const OaksLabRivalStartBattleScript,          SCRIPT_OAKSLAB_RIVAL_START_BATTLE

        # 	dw_const OaksLabRivalEndBattleScript,            SCRIPT_OAKSLAB_RIVAL_END_BATTLE

        # 	dw_const OaksLabRivalStartsExitScript,           SCRIPT_OAKSLAB_RIVAL_STARTS_EXIT

        # 	dw_const OaksLabPlayerWatchRivalExitScript,      SCRIPT_OAKSLAB_PLAYER_WATCH_RIVAL_EXIT

        # 	dw_const OaksLabRivalArrivesAtOaksRequestScript, SCRIPT_OAKSLAB_RIVAL_ARRIVES_AT_OAKS_REQUEST

        # 	dw_const OaksLabOakGivesPokedexScript,           SCRIPT_OAKSLAB_OAK_GIVES_POKEDEX

        # 	dw_const OaksLabRivalLeavesWithPokedexScript,    SCRIPT_OAKSLAB_RIVAL_LEAVES_WITH_POKEDEX

        # 	dw_const OaksLabNoopScript,                      SCRIPT_OAKSLAB_NOOP

        # 

        # LABEL: OaksLabDefaultScript
        # 	CheckEvent EVENT_OAK_APPEARED_IN_PALLET

        # 	ret z

        self.A = [wNPCMovementScriptFunctionNum]
        self.A = self.A & self.A
        # 	ret nz

        self.A = HS_OAKS_LAB_OAK_2
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.HL = wStatusFlags4
        # 	res BIT_NO_BATTLES, [hl]

        # 

        self.A = SCRIPT_OAKSLAB_OAK_ENTERS_LAB
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabOakEntersLabScript
        self.A = OAKSLAB_OAK2
        # 	ldh [hSpriteIndex], a

        self.DE = OakEntryMovement
        # self.MoveSprite()
        # 

        self.A = SCRIPT_OAKSLAB_HIDE_SHOW_OAKS
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OakEntryMovement
        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # LABEL: OaksLabHideShowOaksScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = HS_OAKS_LAB_OAK_2
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_OAKS_LAB_OAK_1
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        # 

        self.A = SCRIPT_OAKSLAB_PLAYER_ENTERS_LAB
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabPlayerEntersLabScript
        # self.Delay3()
        self.HL = wSimulatedJoypadStatesEnd
        self.DE = PlayerEntryMovementRLE
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = 0
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = OAKSLAB_OAK1
        # 	ldh [hSpriteIndex], a

        self.A = 0
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        # 

        self.A = SCRIPT_OAKSLAB_FOLLOWED_OAK
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: PlayerEntryMovementRLE
        # 	db PAD_UP, 8

        # 	db -1 ; end

        # 

        # LABEL: OaksLabFollowedOakScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # 	SetEvent EVENT_FOLLOWED_OAK_INTO_LAB

        # 	SetEvent EVENT_FOLLOWED_OAK_INTO_LAB_2

        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_UP
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        # self.UpdateSprites()
        self.HL = wStatusFlags7
        # 	res BIT_NO_MAP_MUSIC, [hl]

        # self.PlayDefaultMusic()
        # 

        self.A = 0xSCRIPT_OAKSLAB_OAK_CHOOSE_MON_SPEEC
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabOakChooseMonSpeechScript
        self.A = PAD_SELECT | PAD_START | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = TEXT_OAKSLAB_RIVAL_FED_UP_WITH_WAITING
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Delay3()
        self.A = TEXT_OAKSLAB_OAK_CHOOSE_MON
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Delay3()
        self.A = TEXT_OAKSLAB_RIVAL_WHAT_ABOUT_ME
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Delay3()
        self.A = TEXT_OAKSLAB_OAK_BE_PATIENT
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_OAK_ASKED_TO_CHOOSE_MON

        self.A = 0
        # 	ld [wJoyIgnore], a

        # 

        self.A = SCRIPT_OAKSLAB_PLAYER_DONT_GO_AWAY_SCRIPT
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabPlayerDontGoAwayScript
        self.A = [wYCoord]
        # Compare A with 6
        # 	ret nz

        self.A = OAKSLAB_OAK1
        # 	ldh [hSpriteIndex], a

        self.A = 0  #  SPRITE_FACING_DOWN
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = 0  #  SPRITE_FACING_DOWN
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        # self.UpdateSprites()
        self.A = TEXT_OAKSLAB_OAK_DONT_GO_AWAY_YET
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = PAD_UP
        # 	ld [wSimulatedJoypadStatesEnd], a

        # self.StartSimulatingJoypadStates()
        self.A = PLAYER_DIR_UP
        # 	ld [wPlayerMovingDirection], a

        # 

        self.A = SCRIPT_OAKSLAB_PLAYER_FORCED_TO_WALK_BACK_SCRIPT
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabPlayerForcedToWalkBackScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        # 

        self.A = SCRIPT_OAKSLAB_PLAYER_DONT_GO_AWAY_SCRIPT
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabChoseStarterScript
        self.A = [wPlayerStarter]
        # Compare A with STARTER1
        # Jump to z, .Charmander
        # Compare A with STARTER2
        # Jump to z, .Squirtle
        # Jump to .Bulbasaur
        # .Charmander

        self.DE = .MiddleBallMovement1
        self.A = [wYCoord]
        # Compare A with 4  #  is the player standing below the table?
        # Jump to z, .moveBlue
        self.DE = .MiddleBallMovement2
        # Jump to .moveBlue
        # 

        # .MiddleBallMovement1

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # .MiddleBallMovement2

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db -1 ; end

        # 

        # .Squirtle

        self.DE = .RightBallMovement1
        self.A = [wYCoord]
        # Compare A with 4  #  is the player standing below the table?
        # Jump to z, .moveBlue
        self.DE = .RightBallMovement2
        # Jump to .moveBlue
        # 

        # .RightBallMovement1

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # .RightBallMovement2

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db -1 ; end

        # 

        # .Bulbasaur

        self.DE = .LeftBallMovement1
        self.A = [wXCoord]
        # Compare A with 9  #  is the player standing to the right of the table?
        # Jump to nz, .moveBlue
        # Stack operation: push hl
        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = SPRITESTATEDATA1_YPIXELS
        # 	ldh [hSpriteDataOffset], a

        # self.GetPointerWithinSpriteStateData1()
        # Stack operation: push hl
        # 	ld [hl], $4c ; SPRITESTATEDATA1_YPIXELS

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], $0 ; SPRITESTATEDATA1_XPIXELS

        # Stack operation: pop hl
        self.H = (self.H + 1) & 0xFF
        # 	ld [hl], 8 ; SPRITESTATEDATA2_MAPY

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], 9 ; SPRITESTATEDATA2_MAPX

        self.DE = .LeftBallMovement2  #  the rival is not currently onscreen, so account for that
        # Stack operation: pop hl
        # Jump to .moveBlue
        # 

        # .LeftBallMovement1

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # .LeftBallMovement2

        # 	db NPC_MOVEMENT_RIGHT

        # 	db -1 ; end

        # 

        # .moveBlue

        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        # 

        self.A = SCRIPT_OAKSLAB_RIVAL_CHOOSES_STARTER
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabRivalChoosesStarterScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = PAD_SELECT | PAD_START | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_UP
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = TEXT_OAKSLAB_RIVAL_ILL_TAKE_THIS_ONE
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = [wRivalStarterBallSpriteIndex]
        # Compare A with OAKSLAB_CHARMANDER_POKE_BALL
        # Jump to nz, .not_charmander
        self.A = HS_STARTER_BALL_1
        # Jump to .hideBallAndContinue
        # .not_charmander

        # Compare A with OAKSLAB_SQUIRTLE_POKE_BALL
        # Jump to nz, .not_squirtle
        self.A = HS_STARTER_BALL_2
        # Jump to .hideBallAndContinue
        # .not_squirtle

        self.A = HS_STARTER_BALL_3
        # .hideBallAndContinue

        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # self.Delay3()
        self.A = [wRivalStarterTemp]
        # 	ld [wRivalStarter], a

        # 	ld [wCurPartySpecies], a

        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_UP
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = TEXT_OAKSLAB_RIVAL_RECEIVED_MON
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_GOT_STARTER

        self.A = 0
        # 	ld [wJoyIgnore], a

        # 

        self.A = SCRIPT_OAKSLAB_RIVAL_CHALLENGES_PLAYER
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabRivalChallengesPlayerScript
        self.A = [wYCoord]
        # Compare A with 6
        # 	ret nz

        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = 0  #  SPRITE_FACING_DOWN
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = PLAYER_DIR_UP
        # 	ld [wPlayerMovingDirection], a

        self.C = BANK(Music_MeetRival)
        self.A = MUSIC_MEET_RIVAL
        # self.PlayMusic()
        self.A = TEXT_OAKSLAB_RIVAL_ILL_TAKE_YOU_ON
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0x1
        # 	ldh [hNPCPlayerRelativePosPerspective], a

        self.A = 0x1
        # 	swap a

        # 	ldh [hNPCSpriteOffset], a

        # 	predef CalcPositionOfPlayerRelativeToNPC

        # 	ldh a, [hNPCPlayerYDistance]

        self.A = (self.A - 1) & 0xFF
        # 	ldh [hNPCPlayerYDistance], a

        # 	predef FindPathToPlayer

        self.DE = wNPCMovementDirections2
        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        # 

        self.A = SCRIPT_OAKSLAB_RIVAL_START_BATTLE
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabRivalStartBattleScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        # 

        # 	; define which team rival uses, and fight it

        self.A = OPP_RIVAL1
        # 	ld [wCurOpponent], a

        self.A = [wRivalStarter]
        # Compare A with STARTER2
        # Jump to nz, .not_squirtle
        self.A = 0x1
        # Jump to .done
        # .not_squirtle

        # Compare A with STARTER3
        # Jump to nz, .not_bulbasaur
        self.A = 0x2
        # Jump to .done
        # .not_bulbasaur

        self.A = 0x3
        # .done

        # 	ld [wTrainerNo], a

        self.A = OAKSLAB_RIVAL
        # 	ld [wSpriteIndex], a

        # self.GetSpritePosition1()
        self.HL = OaksLabRivalIPickedTheWrongPokemonText
        self.DE = OaksLabRivalAmIGreatOrWhatText
        # self.SaveEndBattleTextPointers()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = PLAYER_DIR_UP
        # 	ld [wPlayerMovingDirection], a

        self.A = SCRIPT_OAKSLAB_RIVAL_END_BATTLE
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabRivalEndBattleScript
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = PLAYER_DIR_UP
        # 	ld [wPlayerMovingDirection], a

        # self.UpdateSprites()
        self.A = OAKSLAB_RIVAL
        # 	ld [wSpriteIndex], a

        # self.SetSpritePosition1()
        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = 0  #  SPRITE_FACING_DOWN
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        # 	predef HealParty

        # 	SetEvent EVENT_BATTLED_RIVAL_IN_OAKS_LAB

        # 

        self.A = SCRIPT_OAKSLAB_RIVAL_STARTS_EXIT
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabRivalStartsExitScript
        self.C = 20
        # self.DelayFrames()
        self.A = TEXT_OAKSLAB_RIVAL_SMELL_YOU_LATER
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	farcall Music_RivalAlternateStart

        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.DE = .RivalExitMovement
        # self.MoveSprite()
        self.A = [wXCoord]
        # Compare A with 4
        # 	; move left or right depending on where the player is standing

        # Jump to nz, .moveLeft
        self.A = NPC_MOVEMENT_RIGHT
        # Jump to .next
        # .moveLeft

        self.A = NPC_MOVEMENT_LEFT
        # .next

        # 	ld [wNPCMovementDirections], a

        # 

        self.A = SCRIPT_OAKSLAB_PLAYER_WATCH_RIVAL_EXIT
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # .RivalExitMovement

        # 	db NPC_CHANGE_FACING

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: OaksLabPlayerWatchRivalExitScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # Jump to nz, .checkRivalPosition
        self.A = HS_OAKS_LAB_RIVAL
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = 0
        # 	ld [wJoyIgnore], a

        # self.PlayDefaultMusic()  #  reset to map music
        self.A = SCRIPT_OAKSLAB_NOOP
        # 	ld [wOaksLabCurScript], a

        # Jump to .done
        # ; make the player keep facing the rival as he walks away

        # .checkRivalPosition

        self.A = [wNPCNumScriptedSteps]
        # Compare A with $5
        # Jump to nz, .turnPlayerDown
        self.A = [wXCoord]
        # Compare A with 4
        # Jump to nz, .turnPlayerLeft
        self.A = SPRITE_FACING_RIGHT
        # 	ld [wSpritePlayerStateData1FacingDirection], a

        # Jump to .done
        # .turnPlayerLeft

        self.A = SPRITE_FACING_LEFT
        # 	ld [wSpritePlayerStateData1FacingDirection], a

        # Jump to .done
        # .turnPlayerDown

        # Compare A with $4
        # 	ret nz

        self.A = 0  #  ld a, SPRITE_FACING_DOWN
        # 	ld [wSpritePlayerStateData1FacingDirection], a

        # .done

        return
        # 

        # LABEL: OaksLabRivalArrivesAtOaksRequestScript
        self.A = 0
        # 	ldh [hJoyHeld], a

        # self.EnableAutoTextBoxDrawing()
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # 	farcall Music_RivalAlternateStart

        self.A = TEXT_OAKSLAB_RIVAL_GRAMPS
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.OaksLabCalcRivalMovementScript()
        self.A = HS_OAKS_LAB_RIVAL
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = [wNPCMovementDirections2Index]
        # 	ld [wSavedNPCMovementDirections2Index], a

        self.B = 0
        self.C = self.A
        self.HL = wNPCMovementDirections2
        self.A = NPC_MOVEMENT_UP
        # self.FillMemory()
        # 	ld [hl], $ff

        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.DE = wNPCMovementDirections2
        # self.MoveSprite()
        # 

        self.A = SCRIPT_OAKSLAB_OAK_GIVES_POKEDEX
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabRivalFaceUpOakFaceDownScript
        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_UP
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = OAKSLAB_OAK2
        # 	ldh [hSpriteIndex], a

        self.A = 0  #  SPRITE_FACING_DOWN
        # 	ldh [hSpriteFacingDirection], a

        # Jump to SetSpriteFacingDirectionAndDelay
        # 

        # LABEL: OaksLabOakGivesPokedexScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        # self.EnableAutoTextBoxDrawing()
        # self.PlayDefaultMusic()
        self.A = PAD_SELECT | PAD_START | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # self.OaksLabRivalFaceUpOakFaceDownScript()
        self.A = TEXT_OAKSLAB_RIVAL_WHAT_DID_YOU_CALL_ME_FOR
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.DelayFrame()
        # self.OaksLabRivalFaceUpOakFaceDownScript()
        self.A = TEXT_OAKSLAB_OAK_I_HAVE_A_REQUEST
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.DelayFrame()
        # self.OaksLabRivalFaceUpOakFaceDownScript()
        self.A = TEXT_OAKSLAB_OAK_MY_INVENTION_POKEDEX
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.DelayFrame()
        self.A = TEXT_OAKSLAB_OAK_GOT_POKEDEX
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Delay3()
        self.A = HS_POKEDEX_1
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_POKEDEX_2
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # self.OaksLabRivalFaceUpOakFaceDownScript()
        self.A = TEXT_OAKSLAB_OAK_THAT_WAS_MY_DREAM
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_RIGHT
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        # self.Delay3()
        self.A = TEXT_OAKSLAB_RIVAL_LEAVE_IT_ALL_TO_ME
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_GOT_POKEDEX

        # 	SetEvent EVENT_OAK_GOT_PARCEL

        self.A = HS_LYING_OLD_MAN
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_OLD_MAN
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = [wSavedNPCMovementDirections2Index]
        self.B = 0
        self.C = self.A
        self.HL = wNPCMovementDirections2
        self.A = 0  #  NPC_MOVEMENT_DOWN
        # self.FillMemory()
        # 	ld [hl], $ff

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # 	farcall Music_RivalAlternateStart

        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.DE = wNPCMovementDirections2
        # self.MoveSprite()
        # 

        self.A = SCRIPT_OAKSLAB_RIVAL_LEAVES_WITH_POKEDEX
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabRivalLeavesWithPokedexScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        # self.PlayDefaultMusic()
        self.A = HS_OAKS_LAB_RIVAL
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # 	SetEvent EVENT_1ST_ROUTE22_RIVAL_BATTLE

        # 	ResetEventReuseHL EVENT_2ND_ROUTE22_RIVAL_BATTLE

        # 	SetEventReuseHL EVENT_ROUTE22_RIVAL_WANTS_BATTLE

        self.A = HS_ROUTE_22_RIVAL_1
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = SCRIPT_PALLETTOWN_DAISY
        # 	ld [wPalletTownCurScript], a

        self.A = 0
        # 	ld [wJoyIgnore], a

        # 

        self.A = SCRIPT_OAKSLAB_NOOP
        # 	ld [wOaksLabCurScript], a

        return
        # 

        # LABEL: OaksLabNoopScript
        return
        # 

        # LABEL: OaksLabScript_RemoveParcel
        self.HL = wBagItems
        self.BC = 0
        # .loop

        self.A = [hli]
        # Compare A with $ff
        # 	ret z

        # Compare A with OAKS_PARCEL
        # Jump to z, .foundParcel
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C + 1) & 0xFF
        # Jump to .loop
        # .foundParcel

        self.HL = wNumBagItems
        self.A = self.C
        # 	ld [wWhichPokemon], a

        self.A = 1
        # 	ld [wItemQuantity], a

        # Jump to RemoveItemFromInventory
        # 

        # LABEL: OaksLabCalcRivalMovementScript
        self.A = 0x7c
        # 	ldh [hSpriteScreenYCoord], a

        self.A = 8
        # 	ldh [hSpriteMapXCoord], a

        self.A = [wYCoord]
        # Compare A with 3
        # Jump to nz, .not_below_oak
        self.A = 0x4
        # 	ld [wNPCMovementDirections2Index], a

        self.A = 0x30
        self.B = 11
        # Jump to .done
        # .not_below_oak

        # Compare A with 1
        # Jump to nz, .not_above_oak
        self.A = 0x2
        # 	ld [wNPCMovementDirections2Index], a

        self.A = 0x30
        self.B = 9
        # Jump to .done
        # .not_above_oak

        self.A = 0x3
        # 	ld [wNPCMovementDirections2Index], a

        self.B = 10
        self.A = [wXCoord]
        # Compare A with 4
        # Jump to nz, .not_left_of_oak
        self.A = 0x40
        # Jump to .done
        # .not_left_of_oak

        self.A = 0x20
        # .done

        # 	ldh [hSpriteScreenXCoord], a

        self.A = self.B
        # 	ldh [hSpriteMapYCoord], a

        self.A = OAKSLAB_RIVAL
        # 	ld [wSpriteIndex], a

        # self.SetSpritePosition1()
        return
        # 

        # LABEL: OaksLabLoadTextPointers2Script
        self.HL = OaksLab_TextPointers2
        self.A = self.L
        # 	ld [wCurMapTextPtr], a

        self.A = self.H
        # 	ld [wCurMapTextPtr + 1], a

        return
        # 

        # LABEL: OaksLab_TextPointers
        # 	def_text_pointers

        # 	dw_const OaksLabRivalText,                    TEXT_OAKSLAB_RIVAL

        # 	dw_const OaksLabCharmanderPokeBallText,       TEXT_OAKSLAB_CHARMANDER_POKE_BALL

        # 	dw_const OaksLabSquirtlePokeBallText,         TEXT_OAKSLAB_SQUIRTLE_POKE_BALL

        # 	dw_const OaksLabBulbasaurPokeBallText,        TEXT_OAKSLAB_BULBASAUR_POKE_BALL

        # 	dw_const OaksLabOak1Text,                     TEXT_OAKSLAB_OAK1

        # 	dw_const OaksLabPokedexText,                  TEXT_OAKSLAB_POKEDEX1

        # 	dw_const OaksLabPokedexText,                  TEXT_OAKSLAB_POKEDEX2

        # 	dw_const OaksLabOak2Text,                     TEXT_OAKSLAB_OAK2

        # 	dw_const OaksLabGirlText,                     TEXT_OAKSLAB_GIRL

        # 	dw_const OaksLabScientistText,                TEXT_OAKSLAB_SCIENTIST1

        # 	dw_const OaksLabScientistText,                TEXT_OAKSLAB_SCIENTIST2

        # 	dw_const OaksLabOakDontGoAwayYetText,         TEXT_OAKSLAB_OAK_DONT_GO_AWAY_YET

        # 	dw_const OaksLabRivalIllTakeThisOneText,      TEXT_OAKSLAB_RIVAL_ILL_TAKE_THIS_ONE

        # 	dw_const OaksLabRivalReceivedMonText,         TEXT_OAKSLAB_RIVAL_RECEIVED_MON

        # 	dw_const OaksLabRivalIllTakeYouOnText,        TEXT_OAKSLAB_RIVAL_ILL_TAKE_YOU_ON

        # 	dw_const OaksLabRivalSmellYouLaterText,       TEXT_OAKSLAB_RIVAL_SMELL_YOU_LATER

        # 	dw_const OaksLabRivalFedUpWithWaitingText,    TEXT_OAKSLAB_RIVAL_FED_UP_WITH_WAITING

        # 	dw_const OaksLabOakChooseMonText,             TEXT_OAKSLAB_OAK_CHOOSE_MON

        # 	dw_const OaksLabRivalWhatAboutMeText,         TEXT_OAKSLAB_RIVAL_WHAT_ABOUT_ME

        # 	dw_const OaksLabOakBePatientText,             TEXT_OAKSLAB_OAK_BE_PATIENT

        # 	dw_const OaksLabRivalGrampsText,              TEXT_OAKSLAB_RIVAL_GRAMPS

        # 	dw_const OaksLabRivalWhatDidYouCallMeForText, TEXT_OAKSLAB_RIVAL_WHAT_DID_YOU_CALL_ME_FOR

        # 	dw_const OaksLabOakIHaveARequestText,         TEXT_OAKSLAB_OAK_I_HAVE_A_REQUEST

        # 	dw_const OaksLabOakMyInventionPokedexText,    TEXT_OAKSLAB_OAK_MY_INVENTION_POKEDEX

        # 	dw_const OaksLabOakGotPokedexText,            TEXT_OAKSLAB_OAK_GOT_POKEDEX

        # 	dw_const OaksLabOakThatWasMyDreamText,        TEXT_OAKSLAB_OAK_THAT_WAS_MY_DREAM

        # 	dw_const OaksLabRivalLeaveItAllToMeText,      TEXT_OAKSLAB_RIVAL_LEAVE_IT_ALL_TO_ME

        # 

        # LABEL: OaksLab_TextPointers2
        # 	dw OaksLabRivalText

        # 	dw OaksLabCharmanderPokeBallText

        # 	dw OaksLabSquirtlePokeBallText

        # 	dw OaksLabBulbasaurPokeBallText

        # 	dw OaksLabOak1Text

        # 	dw OaksLabPokedexText

        # 	dw OaksLabPokedexText

        # 	dw OaksLabOak2Text

        # 	dw OaksLabGirlText

        # 	dw OaksLabScientistText

        # 	dw OaksLabScientistText

        # 

        # LABEL: OaksLabRivalText
        # 	text_asm

        # 	CheckEvent EVENT_FOLLOWED_OAK_INTO_LAB_2

        # Jump to nz, .beforeChooseMon
        self.HL = .GrampsIsntAroundText
        # self.PrintText()
        # Jump to .done
        # .beforeChooseMon

        # 	CheckEventReuseA EVENT_GOT_STARTER

        # Jump to nz, .afterChooseMon
        self.HL = .GoAheadAndChooseText
        # self.PrintText()
        # Jump to .done
        # .afterChooseMon

        self.HL = .MyPokemonLooksStrongerText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .GrampsIsntAroundText
        # 	text_far _OaksLabRivalGrampsIsntAroundText

        # 	text_end

        # 

        # LABEL: .GoAheadAndChooseText
        # 	text_far _OaksLabRivalGoAheadAndChooseText

        # 	text_end

        # 

        # LABEL: .MyPokemonLooksStrongerText
        # 	text_far _OaksLabRivalMyPokemonLooksStrongerText

        # 	text_end

        # 

        # LABEL: OaksLabCharmanderPokeBallText
        # 	text_asm

        self.A = STARTER2
        # 	ld [wRivalStarterTemp], a

        self.A = OAKSLAB_SQUIRTLE_POKE_BALL
        # 	ld [wRivalStarterBallSpriteIndex], a

        self.A = STARTER1
        self.B = OAKSLAB_CHARMANDER_POKE_BALL
        # Jump to OaksLabSelectedPokeBallScript
        # 

        # LABEL: OaksLabSquirtlePokeBallText
        # 	text_asm

        self.A = STARTER3
        # 	ld [wRivalStarterTemp], a

        self.A = OAKSLAB_BULBASAUR_POKE_BALL
        # 	ld [wRivalStarterBallSpriteIndex], a

        self.A = STARTER2
        self.B = OAKSLAB_SQUIRTLE_POKE_BALL
        # Jump to OaksLabSelectedPokeBallScript
        # 

        # LABEL: OaksLabBulbasaurPokeBallText
        # 	text_asm

        self.A = STARTER1
        # 	ld [wRivalStarterTemp], a

        self.A = OAKSLAB_CHARMANDER_POKE_BALL
        # 	ld [wRivalStarterBallSpriteIndex], a

        self.A = STARTER3
        self.B = OAKSLAB_BULBASAUR_POKE_BALL
        # 

        # LABEL: OaksLabSelectedPokeBallScript
        # 	ld [wCurPartySpecies], a

        # 	ld [wPokedexNum], a

        self.A = self.B
        # 	ld [wSpriteIndex], a

        # 	CheckEvent EVENT_GOT_STARTER

        # Jump to nz, OaksLabLastMonScript
        # 	CheckEventReuseA EVENT_OAK_ASKED_TO_CHOOSE_MON

        # Jump to nz, OaksLabShowPokeBallPokemonScript
        self.HL = OaksLabThoseArePokeBallsText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: OaksLabThoseArePokeBallsText
        # 	text_far _OaksLabThoseArePokeBallsText

        # 	text_end

        # 

        # LABEL: OaksLabShowPokeBallPokemonScript
        self.A = OAKSLAB_OAK1
        # 	ldh [hSpriteIndex], a

        self.A = SPRITESTATEDATA1_FACINGDIRECTION
        # 	ldh [hSpriteDataOffset], a

        # self.GetPointerWithinSpriteStateData1()
        # 	ld [hl], SPRITE_FACING_DOWN

        self.A = OAKSLAB_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = SPRITESTATEDATA1_FACINGDIRECTION
        # 	ldh [hSpriteDataOffset], a

        # self.GetPointerWithinSpriteStateData1()
        # 	ld [hl], SPRITE_FACING_RIGHT

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # 	predef StarterDex

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.ReloadMapData()
        self.C = 10
        # self.DelayFrames()
        self.A = [wSpriteIndex]
        # Compare A with OAKSLAB_CHARMANDER_POKE_BALL
        # Jump to z, OaksLabYouWantCharmanderText
        # Compare A with OAKSLAB_SQUIRTLE_POKE_BALL
        # Jump to z, OaksLabYouWantSquirtleText
        # Jump to OaksLabYouWantBulbasaurText
        # 

        # LABEL: OaksLabYouWantCharmanderText
        self.HL = .Text
        # Jump to OaksLabMonChoiceMenu
        # LABEL: .Text
        # 	text_far _OaksLabYouWantCharmanderText

        # 	text_end

        # 

        # LABEL: OaksLabYouWantSquirtleText
        self.HL = .Text
        # Jump to OaksLabMonChoiceMenu
        # LABEL: .Text
        # 	text_far _OaksLabYouWantSquirtleText

        # 	text_end

        # 

        # LABEL: OaksLabYouWantBulbasaurText
        self.HL = .Text
        # Jump to OaksLabMonChoiceMenu
        # LABEL: .Text
        # 	text_far _OaksLabYouWantBulbasaurText

        # 	text_end

        # 

        # LABEL: OaksLabMonChoiceMenu
        # self.PrintText()
        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        # self.YesNoChoice()  #  yes/no menu
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, OaksLabMonChoiceEnd
        self.A = [wCurPartySpecies]
        # 	ld [wPlayerStarter], a

        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.A = [wSpriteIndex]
        # Compare A with OAKSLAB_CHARMANDER_POKE_BALL
        # Jump to nz, .not_charmander
        self.A = HS_STARTER_BALL_1
        # Jump to .continue
        # .not_charmander

        # Compare A with OAKSLAB_SQUIRTLE_POKE_BALL
        # Jump to nz, .not_squirtle
        self.A = HS_STARTER_BALL_2
        # Jump to .continue
        # .not_squirtle

        self.A = HS_STARTER_BALL_3
        # .continue

        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = OaksLabMonEnergeticText
        # self.PrintText()
        self.HL = OaksLabReceivedMonText
        # self.PrintText()
        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        self.A = 5
        # 	ld [wCurEnemyLevel], a

        self.A = [wCurPartySpecies]
        # 	ld [wPokedexNum], a

        # self.AddPartyMon()
        self.HL = wStatusFlags4
        # 	set BIT_GOT_STARTER, [hl]

        self.A = PAD_SELECT | PAD_START | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_OAKSLAB_CHOSE_STARTER_SCRIPT
        # 	ld [wOaksLabCurScript], a

        # LABEL: OaksLabMonChoiceEnd
        # Jump to TextScriptEnd
        # 

        # LABEL: OaksLabMonEnergeticText
        # 	text_far _OaksLabMonEnergeticText

        # 	text_end

        # 

        # LABEL: OaksLabReceivedMonText
        # 	text_far _OaksLabReceivedMonText

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: OaksLabLastMonScript
        self.A = OAKSLAB_OAK1
        # 	ldh [hSpriteIndex], a

        self.A = SPRITESTATEDATA1_FACINGDIRECTION
        # 	ldh [hSpriteDataOffset], a

        # self.GetPointerWithinSpriteStateData1()
        # 	ld [hl], SPRITE_FACING_DOWN

        self.HL = OaksLabLastMonText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: OaksLabLastMonText
        # 	text_far _OaksLabLastMonText

        # 	text_end

        # 

        # LABEL: OaksLabOak1Text
        # 	text_asm

        # 	CheckEvent EVENT_PALLET_AFTER_GETTING_POKEBALLS

        # Jump to nz, .already_got_poke_balls
        self.HL = wPokedexOwned
        self.B = wPokedexOwnedEnd - wPokedexOwned
        # self.CountSetBits()
        self.A = [wNumSetBits]
        # Compare A with 2
        # Jump to c, .check_for_poke_balls
        # 	CheckEvent EVENT_GOT_POKEDEX

        # Jump to z, .check_for_poke_balls
        # .already_got_poke_balls

        self.HL = .HowIsYourPokedexComingText
        # self.PrintText()
        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        # 	predef DisplayDexRating

        # Jump to .done
        # .check_for_poke_balls

        self.B = POKE_BALL
        # self.IsItemInBag()
        # Jump to nz, .come_see_me_sometimes
        # 	CheckEvent EVENT_BEAT_ROUTE22_RIVAL_1ST_BATTLE

        # Jump to nz, .give_poke_balls
        # 	CheckEvent EVENT_GOT_POKEDEX

        # Jump to nz, .mon_around_the_world
        # 	CheckEventReuseA EVENT_BATTLED_RIVAL_IN_OAKS_LAB

        # Jump to nz, .check_got_parcel
        self.A = [wStatusFlags4]
        # 	bit BIT_GOT_STARTER, a

        # Jump to nz, .already_got_pokemon
        self.HL = .WhichPokemonDoYouWantText
        # self.PrintText()
        # Jump to .done
        # .already_got_pokemon

        self.HL = .YourPokemonCanFightText
        # self.PrintText()
        # Jump to .done
        # .check_got_parcel

        self.B = OAKS_PARCEL
        # self.IsItemInBag()
        # Jump to nz, .got_parcel
        self.HL = .RaiseYourYoungPokemonText
        # self.PrintText()
        # Jump to .done
        # .got_parcel

        self.HL = .DeliverParcelText
        # self.PrintText()
        # self.OaksLabScript_RemoveParcel()
        self.A = SCRIPT_OAKSLAB_RIVAL_ARRIVES_AT_OAKS_REQUEST
        # 	ld [wOaksLabCurScript], a

        # Jump to .done
        # .mon_around_the_world

        self.HL = .PokemonAroundTheWorldText
        # self.PrintText()
        # Jump to .done
        # .give_poke_balls

        # 	CheckAndSetEvent EVENT_GOT_POKEBALLS_FROM_OAK

        # Jump to nz, .come_see_me_sometimes
        # 	lb bc, POKE_BALL, 5

        # self.GiveItem()
        self.HL = .GivePokeballsText
        # self.PrintText()
        # Jump to .done
        # .come_see_me_sometimes

        self.HL = .ComeSeeMeSometimesText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .WhichPokemonDoYouWantText
        # 	text_far _OaksLabOak1WhichPokemonDoYouWantText

        # 	text_end

        # 

        # LABEL: .YourPokemonCanFightText
        # 	text_far _OaksLabOak1YourPokemonCanFightText

        # 	text_end

        # 

        # LABEL: .RaiseYourYoungPokemonText
        # 	text_far _OaksLabOak1RaiseYourYoungPokemonText

        # 	text_end

        # 

        # LABEL: .DeliverParcelText
        # 	text_far _OaksLabOak1DeliverParcelText

        # 	sound_get_key_item

        # 	text_far _OaksLabOak1ParcelThanksText

        # 	text_end

        # 

        # LABEL: .PokemonAroundTheWorldText
        # 	text_far _OaksLabOak1PokemonAroundTheWorldText

        # 	text_end

        # 

        # LABEL: .GivePokeballsText
        # 	text_far _OaksLabOak1ReceivedPokeballsText

        # 	sound_get_key_item

        # 	text_far _OaksLabGivePokeballsExplanationText

        # 	text_end

        # 

        # LABEL: .ComeSeeMeSometimesText
        # 	text_far _OaksLabOak1ComeSeeMeSometimesText

        # 	text_end

        # 

        # LABEL: .HowIsYourPokedexComingText
        # 	text_far _OaksLabOak1HowIsYourPokedexComingText

        # 	text_end

        # 

        # LABEL: OaksLabPokedexText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabPokedexText

        # 	text_end

        # 

        # LABEL: OaksLabOak2Text
        # 	text_far _OaksLabOak2Text

        # 	text_end

        # 

        # LABEL: OaksLabGirlText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabGirlText

        # 	text_end

        # 

        # LABEL: OaksLabRivalFedUpWithWaitingText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabRivalFedUpWithWaitingText

        # 	text_end

        # 

        # LABEL: OaksLabOakChooseMonText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabOakChooseMonText

        # 	text_end

        # 

        # LABEL: OaksLabRivalWhatAboutMeText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabRivalWhatAboutMeText

        # 	text_end

        # 

        # LABEL: OaksLabOakBePatientText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabOakBePatientText

        # 	text_end

        # 

        # LABEL: OaksLabOakDontGoAwayYetText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabOakDontGoAwayYetText

        # 	text_end

        # 

        # LABEL: OaksLabRivalIllTakeThisOneText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabRivalIllTakeThisOneText

        # 	text_end

        # 

        # LABEL: OaksLabRivalReceivedMonText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabRivalReceivedMonText

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: OaksLabRivalIllTakeYouOnText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabRivalIllTakeYouOnText

        # 	text_end

        # 

        # LABEL: OaksLabRivalIPickedTheWrongPokemonText
        # 	text_far _OaksLabRivalIPickedTheWrongPokemonText

        # 	text_end

        # 

        # LABEL: OaksLabRivalAmIGreatOrWhatText
        # 	text_far _OaksLabRivalAmIGreatOrWhatText

        # 	text_end

        # 

        # LABEL: OaksLabRivalSmellYouLaterText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabRivalSmellYouLaterText

        # 	text_end

        # 

        # LABEL: OaksLabRivalGrampsText
        # 	text_far _OaksLabRivalGrampsText

        # 	text_end

        # 

        # LABEL: OaksLabRivalWhatDidYouCallMeForText
        # 	text_far _OaksLabRivalWhatDidYouCallMeForText

        # 	text_end

        # 

        # LABEL: OaksLabOakIHaveARequestText
        # 	text_far _OaksLabOakIHaveARequestText

        # 	text_end

        # 

        # LABEL: OaksLabOakMyInventionPokedexText
        # 	text_far _OaksLabOakMyInventionPokedexText

        # 	text_end

        # 

        # LABEL: OaksLabOakGotPokedexText
        # 	text_far _OaksLabOakGotPokedexText

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: OaksLabOakThatWasMyDreamText
        # 	text_far _OaksLabOakThatWasMyDreamText

        # 	text_end

        # 

        # LABEL: OaksLabRivalLeaveItAllToMeText
        # 	text_far _OaksLabRivalLeaveItAllToMeText

        # 	text_end

        # 

        # LABEL: OaksLabScientistText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _OaksLabScientistText

        # 	text_end


