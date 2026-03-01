class Z80_scripts_ChampionsRoom:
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
        # LABEL: ChampionsRoom_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = ChampionsRoom_ScriptPointers
        self.A = [wChampionsRoomCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: ResetRivalScript
        self.A = 0  #  SCRIPT_CHAMPIONSROOM_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: ChampionsRoom_ScriptPointers
        # 	def_script_pointers

        # 	dw_const ChampionsRoomDefaultScript,                  SCRIPT_CHAMPIONSROOM_DEFAULT

        # 	dw_const ChampionsRoomPlayerEntersScript,             SCRIPT_CHAMPIONSROOM_PLAYER_ENTERS

        # 	dw_const ChampionsRoomRivalReadyToBattleScript,       SCRIPT_CHAMPIONSROOM_RIVAL_READY_TO_BATTLE

        # 	dw_const ChampionsRoomRivalDefeatedScript,            SCRIPT_CHAMPIONSROOM_RIVAL_DEFEATED

        # 	dw_const ChampionsRoomOakArrivesScript,               SCRIPT_CHAMPIONSROOM_OAK_ARRIVES

        # 	dw_const ChampionsRoomOakCongratulatesPlayerScript,   SCRIPT_CHAMPIONSROOM_OAK_CONGRATULATES_PLAYER

        # 	dw_const ChampionsRoomOakDisappointedWithRivalScript, SCRIPT_CHAMPIONSROOM_OAK_DISAPPOINTED_WITH_RIVAL

        # 	dw_const ChampionsRoomOakComeWithMeScript,            SCRIPT_CHAMPIONSROOM_OAK_COME_WITH_ME

        # 	dw_const ChampionsRoomOakExitsScript,                 SCRIPT_CHAMPIONSROOM_OAK_EXITS

        # 	dw_const ChampionsRoomPlayerFollowsOakScript,         SCRIPT_CHAMPIONSROOM_PLAYER_FOLLOWS_OAK

        # 	dw_const ChampionsRoomCleanupScript,                  SCRIPT_CHAMPIONSROOM_CLEANUP_SCRIPT

        # 

        # LABEL: ChampionsRoomDefaultScript
        return
        # 

        # LABEL: ChampionsRoomPlayerEntersScript
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.HL = wSimulatedJoypadStatesEnd
        self.DE = RivalEntrance_RLEMovement
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_CHAMPIONSROOM_RIVAL_READY_TO_BATTLE
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: RivalEntrance_RLEMovement
        # 	db PAD_UP, 1

        # 	db PAD_RIGHT, 1

        # 	db PAD_UP, 3

        # 	db -1 ; end

        # 

        # LABEL: ChampionsRoomRivalReadyToBattleScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.HL = wOptions
        # 	res BIT_BATTLE_ANIMATION, [hl]

        self.A = TEXT_CHAMPIONSROOM_RIVAL
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Delay3()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = RivalDefeatedText
        self.DE = RivalVictoryText
        # self.SaveEndBattleTextPointers()
        self.A = OPP_RIVAL3
        # 	ld [wCurOpponent], a

        # 

        # 	; select which team to use during the encounter

        self.A = [wRivalStarter]
        # Compare A with STARTER2
        # Jump to nz, .NotStarter2
        self.A = 0x1
        # Jump to .saveTrainerId
        # .NotStarter2

        # Compare A with STARTER3
        # Jump to nz, .NotStarter3
        self.A = 0x2
        # Jump to .saveTrainerId
        # .NotStarter3

        self.A = 0x3
        # .saveTrainerId

        # 	ld [wTrainerNo], a

        # 

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = SCRIPT_CHAMPIONSROOM_RIVAL_DEFEATED
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: ChampionsRoomRivalDefeatedScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, ResetRivalScript
        # self.UpdateSprites()
        # 	SetEvent EVENT_BEAT_CHAMPION_RIVAL

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = TEXT_CHAMPIONSROOM_RIVAL
        # 	ldh [hTextID], a

        # self.ChampionsRoom_DisplayTextID_AllowABSelectStart()
        self.A = CHAMPIONSROOM_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.A = SCRIPT_CHAMPIONSROOM_OAK_ARRIVES
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: ChampionsRoomOakArrivesScript
        # 	farcall Music_Cities1AlternateTempo

        self.A = TEXT_CHAMPIONSROOM_OAK
        # 	ldh [hTextID], a

        # self.ChampionsRoom_DisplayTextID_AllowABSelectStart()
        self.A = CHAMPIONSROOM_OAK
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.DE = OakEntranceAfterVictoryMovement
        self.A = CHAMPIONSROOM_OAK
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = HS_CHAMPIONS_ROOM_OAK
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = SCRIPT_CHAMPIONSROOM_OAK_CONGRATULATES_PLAYER
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: OakEntranceAfterVictoryMovement
        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # LABEL: ChampionsRoomOakCongratulatesPlayerScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = PLAYER_DIR_LEFT
        # 	ld [wPlayerMovingDirection], a

        self.A = CHAMPIONSROOM_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_LEFT
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = CHAMPIONSROOM_OAK
        # 	ldh [hSpriteIndex], a

        self.A = 0  #  SPRITE_FACING_DOWN
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = TEXT_CHAMPIONSROOM_OAK_CONGRATULATES_PLAYER
        # 	ldh [hTextID], a

        # self.ChampionsRoom_DisplayTextID_AllowABSelectStart()
        self.A = SCRIPT_CHAMPIONSROOM_OAK_DISAPPOINTED_WITH_RIVAL
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: ChampionsRoomOakDisappointedWithRivalScript
        self.A = CHAMPIONSROOM_OAK
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_RIGHT
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = TEXT_CHAMPIONSROOM_OAK_DISAPPOINTED_WITH_RIVAL
        # 	ldh [hTextID], a

        # self.ChampionsRoom_DisplayTextID_AllowABSelectStart()
        self.A = SCRIPT_CHAMPIONSROOM_OAK_COME_WITH_ME
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: ChampionsRoomOakComeWithMeScript
        self.A = CHAMPIONSROOM_OAK
        # 	ldh [hSpriteIndex], a

        self.A = 0  #  SPRITE_FACING_DOWN
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = TEXT_CHAMPIONSROOM_OAK_COME_WITH_ME
        # 	ldh [hTextID], a

        # self.ChampionsRoom_DisplayTextID_AllowABSelectStart()
        self.DE = OakExitChampionsRoomMovement
        self.A = CHAMPIONSROOM_OAK
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = SCRIPT_CHAMPIONSROOM_OAK_EXITS
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: OakExitChampionsRoomMovement
        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # LABEL: ChampionsRoomOakExitsScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = HS_CHAMPIONS_ROOM_OAK
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = SCRIPT_CHAMPIONSROOM_PLAYER_FOLLOWS_OAK
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: ChampionsRoomPlayerFollowsOakScript
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.HL = wSimulatedJoypadStatesEnd
        self.DE = WalkToHallOfFame_RLEMovement
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_CHAMPIONSROOM_CLEANUP_SCRIPT
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: WalkToHallOfFame_RLEMovement
        # 	db PAD_UP, 4

        # 	db PAD_LEFT, 1

        # 	db -1 ; end

        # 

        # LABEL: ChampionsRoomCleanupScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_CHAMPIONSROOM_DEFAULT
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: ChampionsRoom_DisplayTextID_AllowABSelectStart
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # self.DisplayTextID()
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        return
        # 

        # LABEL: ChampionsRoom_TextPointers
        # 	def_text_pointers

        # 	dw_const ChampionsRoomRivalText,                    TEXT_CHAMPIONSROOM_RIVAL

        # 	dw_const ChampionsRoomOakText,                      TEXT_CHAMPIONSROOM_OAK

        # 	dw_const ChampionsRoomOakCongratulatesPlayerText,   TEXT_CHAMPIONSROOM_OAK_CONGRATULATES_PLAYER

        # 	dw_const ChampionsRoomOakDisappointedWithRivalText, TEXT_CHAMPIONSROOM_OAK_DISAPPOINTED_WITH_RIVAL

        # 	dw_const ChampionsRoomOakComeWithMeText,            TEXT_CHAMPIONSROOM_OAK_COME_WITH_ME

        # 

        # LABEL: ChampionsRoomRivalText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_CHAMPION_RIVAL

        self.HL = .IntroText
        # Jump to z, .printText
        self.HL = ChampionsRoomRivalAfterBattleText
        # .printText

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .IntroText
        # 	text_far _ChampionsRoomRivalIntroText

        # 	text_end

        # 

        # LABEL: RivalDefeatedText
        # 	text_far _RivalDefeatedText

        # 	text_end

        # 

        # LABEL: RivalVictoryText
        # 	text_far _RivalVictoryText

        # 	text_end

        # 

        # LABEL: ChampionsRoomRivalAfterBattleText
        # 	text_far _ChampionsRoomRivalAfterBattleText

        # 	text_end

        # 

        # LABEL: ChampionsRoomOakText
        # 	text_far _ChampionsRoomOakText

        # 	text_end

        # 

        # LABEL: ChampionsRoomOakCongratulatesPlayerText
        # 	text_asm

        self.A = [wPlayerStarter]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _ChampionsRoomOakCongratulatesPlayerText

        # 	text_end

        # 

        # LABEL: ChampionsRoomOakDisappointedWithRivalText
        # 	text_far _ChampionsRoomOakDisappointedWithRivalText

        # 	text_end

        # 

        # LABEL: ChampionsRoomOakComeWithMeText
        # 	text_far _ChampionsRoomOakComeWithMeText

        # 	text_end


