class Z80_scripts_SilphCo7F:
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
        # LABEL: SilphCo7F_Script
        # self.SilphCo7F_GateCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SilphCo7TrainerHeaders
        self.DE = SilphCo7F_ScriptPointers
        self.A = [wSilphCo7FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSilphCo7FCurScript], a

        return
        # 

        # LABEL: SilphCo7F_GateCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = .GateCoordinates
        # self.SilphCo7F_SetCardKeyDoorYScript()
        # self.SilphCo7F_UnlockedDoorEventScript()
        # 	CheckEvent EVENT_SILPH_CO_7_UNLOCKED_DOOR1

        # Jump to nz, .unlock_door1
        # Stack operation: push af
        self.A = 0x54
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 3, 5

        # 	predef ReplaceTileBlock

        # Stack operation: pop af
        # .unlock_door1

        # 	CheckEventAfterBranchReuseA EVENT_SILPH_CO_7_UNLOCKED_DOOR2, EVENT_SILPH_CO_7_UNLOCKED_DOOR1

        # Jump to nz, .unlock_door2
        # Stack operation: push af
        self.A = 0x54
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 2, 10

        # 	predef ReplaceTileBlock

        # Stack operation: pop af
        # .unlock_door2

        # 	CheckEventAfterBranchReuseA EVENT_SILPH_CO_7_UNLOCKED_DOOR3, EVENT_SILPH_CO_7_UNLOCKED_DOOR2

        # 	ret nz

        self.A = 0x54
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 6, 10

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: .GateCoordinates
        # 	dbmapcoord  5,  3

        # 	dbmapcoord 10,  2

        # 	dbmapcoord 10,  6

        # 	db -1 ; end

        # 

        # LABEL: SilphCo7F_SetCardKeyDoorYScript
        # Stack operation: push hl
        self.HL = wCardKeyDoorY
        self.A = [hli]
        self.B = self.A
        self.A = [hl]
        self.C = self.A
        self.A = 0
        # 	ldh [hUnlockedSilphCoDoors], a

        # Stack operation: pop hl
        # .loop_check_doors

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .exit_loop
        # Stack operation: push hl
        self.HL = hUnlockedSilphCoDoors
        # 	inc [hl]

        # Stack operation: pop hl
        # Compare A with b
        # Jump to z, .check_y_coord
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop_check_doors
        # .check_y_coord

        self.A = [hli]
        # Compare A with c
        # Jump to nz, .loop_check_doors
        self.HL = wCardKeyDoorY
        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], a

        return
        # .exit_loop

        self.A = 0
        # 	ldh [hUnlockedSilphCoDoors], a

        return
        # 

        # LABEL: SilphCo7F_UnlockedDoorEventScript
        # 	EventFlagAddress hl, EVENT_SILPH_CO_7_UNLOCKED_DOOR1

        # 	ldh a, [hUnlockedSilphCoDoors]

        self.A = self.A & self.A
        # 	ret z

        # Compare A with $1
        # Jump to nz, .unlock_door1
        # 	SetEventReuseHL EVENT_SILPH_CO_7_UNLOCKED_DOOR1

        return
        # .unlock_door1

        # Compare A with $2
        # Jump to nz, .unlock_door2
        # 	SetEventAfterBranchReuseHL EVENT_SILPH_CO_7_UNLOCKED_DOOR2, EVENT_SILPH_CO_7_UNLOCKED_DOOR1

        return
        # .unlock_door2

        # 	SetEventAfterBranchReuseHL EVENT_SILPH_CO_7_UNLOCKED_DOOR3, EVENT_SILPH_CO_7_UNLOCKED_DOOR1

        return
        # 

        # LABEL: SilphCo7FSetDefaultScript
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 

        # LABEL: SilphCo7FSetCurScript
        # 	ld [wSilphCo7FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: SilphCo7F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const SilphCo7FDefaultScript,                SCRIPT_SILPHCO7F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SILPHCO7F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SILPHCO7F_END_BATTLE

        # 	dw_const SilphCo7FRivalStartBattleScript,       SCRIPT_SILPHCO7F_RIVAL_START_BATTLE

        # 	dw_const SilphCo7FRivalAfterBattleScript,       SCRIPT_SILPHCO7F_RIVAL_AFTER_BATTLE

        # 	dw_const SilphCo7FRivalExitScript,              SCRIPT_SILPHCO7F_RIVAL_EXIT

        # 

        # LABEL: SilphCo7FDefaultScript
        # 	CheckEvent EVENT_BEAT_SILPH_CO_RIVAL

        # Jump to nz, CheckFightingMapTrainers
        self.HL = .RivalEncounterCoordinates
        # self.ArePlayerCoordsInArray()
        # Jump to nc, CheckFightingMapTrainers
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerMovingDirection], a

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.C = BANK(Music_MeetRival)
        self.A = MUSIC_MEET_RIVAL
        # self.PlayMusic()
        self.A = TEXT_SILPHCO7F_RIVAL
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SILPHCO7F_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.DE = .RivalMovementUp
        self.A = [wCoordIndex]
        # 	ld [wSavedCoordIndex], a

        # Compare A with 1  #  index of second, lower entry in .RivalEncounterCoordinates
        # Jump to z, .full_rival_movement
        self.DE = (self.DE + 1) & 0xFF
        # .full_rival_movement

        self.A = SILPHCO7F_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = SCRIPT_SILPHCO7F_RIVAL_START_BATTLE
        # Jump to SilphCo7FSetCurScript
        # 

        # LABEL: .RivalEncounterCoordinates
        # 	dbmapcoord  3,  2

        # 	dbmapcoord  3,  3

        # 	db -1 ; end

        # 

        # LABEL: .RivalMovementUp
        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # LABEL: SilphCo7FRivalStartBattleScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = TEXT_SILPHCO7F_RIVAL_WAITED_HERE
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Delay3()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = SilphCo7FRivalDefeatedText
        self.DE = SilphCo7FRivalVictoryText
        # self.SaveEndBattleTextPointers()
        self.A = OPP_RIVAL2
        # 	ld [wCurOpponent], a

        self.A = [wRivalStarter]
        # Compare A with STARTER2
        # Jump to nz, .not_starter_2
        self.A = 0x7
        # Jump to .set_trainer_no
        # .not_starter_2

        # Compare A with STARTER3
        # Jump to nz, .no_starter_3
        self.A = 0x8
        # Jump to .set_trainer_no
        # .no_starter_3

        self.A = 0x9
        # .set_trainer_no

        # 	ld [wTrainerNo], a

        self.A = SCRIPT_SILPHCO7F_RIVAL_AFTER_BATTLE
        # Jump to SilphCo7FSetCurScript
        # 

        # LABEL: SilphCo7FRivalAfterBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, SilphCo7FSetDefaultScript
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	SetEvent EVENT_BEAT_SILPH_CO_RIVAL

        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerMovingDirection], a

        self.A = SILPHCO7F_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_UP
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = TEXT_SILPHCO7F_RIVAL_GOOD_LUCK_TO_YOU
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # 	farcall Music_RivalAlternateStart

        self.DE = .RivalWalkAroundPlayerMovement
        self.A = [wSavedCoordIndex]
        # Compare A with 1  #  index of second, lower entry in SilphCo7FDefaultScript.RivalEncounterCoordinates
        # Jump to nz, .walk_around_player
        self.DE = .RivalExitRightMovement
        # .walk_around_player

        self.A = SILPHCO7F_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = SCRIPT_SILPHCO7F_RIVAL_EXIT
        # Jump to SilphCo7FSetCurScript
        # 

        # LABEL: .RivalExitRightMovement
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db -1 ; end

        # 

        # LABEL: .RivalWalkAroundPlayerMovement
        # 	db NPC_MOVEMENT_LEFT

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: SilphCo7FRivalExitScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = HS_SILPH_CO_7F_RIVAL
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # self.PlayDefaultMusic()
        self.A = 0
        # 	ld [wJoyIgnore], a

        # Jump to SilphCo7FSetCurScript
        # 

        # LABEL: SilphCo7F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo7FSilphWorkerM1Text,      TEXT_SILPHCO7F_SILPH_WORKER_M1

        # 	dw_const SilphCo7FSilphWorkerM2Text,      TEXT_SILPHCO7F_SILPH_WORKER_M2

        # 	dw_const SilphCo7FSilphWorkerM3Text,      TEXT_SILPHCO7F_SILPH_WORKER_M3

        # 	dw_const SilphCo7FSilphWorkerM4Text,      TEXT_SILPHCO7F_SILPH_WORKER_M4

        # 	dw_const SilphCo7FRocket1Text,            TEXT_SILPHCO7F_ROCKET1

        # 	dw_const SilphCo7FScientistText,          TEXT_SILPHCO7F_SCIENTIST

        # 	dw_const SilphCo7FRocket2Text,            TEXT_SILPHCO7F_ROCKET2

        # 	dw_const SilphCo7FRocket3Text,            TEXT_SILPHCO7F_ROCKET3

        # 	dw_const SilphCo7FRivalText,              TEXT_SILPHCO7F_RIVAL

        # 	dw_const PickUpItemText,                  TEXT_SILPHCO7F_CALCIUM

        # 	dw_const PickUpItemText,                  TEXT_SILPHCO7F_TM_SWORDS_DANCE

        # 	dw_const PickUpItemText,                  TEXT_SILPHCO7F_UNREFERENCED_ITEM ; unreferenced

        # 	dw_const SilphCo7FRivalWaitedHereText,    TEXT_SILPHCO7F_RIVAL_WAITED_HERE

        # 	dw_const SilphCo7FRivalDefeatedText,      TEXT_SILPHCO7F_RIVAL_DEFEATED

        # 	dw_const SilphCo7FRivalGoodLuckToYouText, TEXT_SILPHCO7F_RIVAL_GOOD_LUCK_TO_YOU

        # 

        # LABEL: SilphCo7TrainerHeaders
        # 	def_trainers 5

        # LABEL: SilphCo7TrainerHeader0
        # 	trainer EVENT_BEAT_SILPH_CO_7F_TRAINER_0, 2, SilphCo7FRocket1BattleText, SilphCo7FRocket1EndBattleText, SilphCo7FRocket1AfterBattleText

        # LABEL: SilphCo7TrainerHeader1
        # 	trainer EVENT_BEAT_SILPH_CO_7F_TRAINER_1, 3, SilphCo7FScientistBattleText, SilphCo7FScientistEndBattleText, SilphCo7FScientistAfterBattleText

        # LABEL: SilphCo7TrainerHeader2
        # 	trainer EVENT_BEAT_SILPH_CO_7F_TRAINER_2, 3, SilphCo7FRocket2BattleText, SilphCo7FRocket2EndBattleText, SilphCo7FRocket2AfterBattleText

        # LABEL: SilphCo7TrainerHeader3
        # 	trainer EVENT_BEAT_SILPH_CO_7F_TRAINER_3, 4, SilphCo7FRocket3BattleText, SilphCo7FRocket3EndBattleText, SilphCo7FRocket3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SilphCo7FSilphWorkerM1Text
        # ; lapras guy

        # 	text_asm

        self.A = [wStatusFlags4]
        # 	bit BIT_GOT_LAPRAS, a

        # Jump to z, .give_lapras
        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        # Jump to nz, .saved_silph
        self.HL = .IsOurPresidentOkText
        # self.PrintText()
        # Jump to .done
        # .give_lapras

        self.HL = .HaveThisPokemonText
        # self.PrintText()
        # 	lb bc, LAPRAS, 15

        # self.GivePokemon()
        # Jump to nc, .done
        self.A = [wAddedToParty]
        self.A = self.A & self.A
        # self.z, WaitForTextScrollButtonPress()
        # self.EnableAutoTextBoxDrawing()
        self.HL = .LaprasDescriptionText
        # self.PrintText()
        self.HL = wStatusFlags4
        # 	set BIT_GOT_LAPRAS, [hl]

        # Jump to .done
        # .saved_silph

        self.HL = .SavedText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # .HaveThisPokemonText

        # 	text_far _SilphCo7FSilphWorkerM1HaveThisPokemonText

        # 	text_end

        # 

        # .LaprasDescriptionText

        # 	text_far _SilphCo7FSilphWorkerM1LaprasDescriptionText

        # 	text_end

        # 

        # .IsOurPresidentOkText

        # 	text_far _SilphCo7FSilphWorkerM1IsOurPresidentOkText

        # 	text_end

        # 

        # .SavedText

        # 	text_far _SilphCo7FSilphWorkerM1SavedText

        # 	text_end

        # 

        # LABEL: SilphCo7FSilphWorkerM2Text
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        # Jump to nz, .saved_silph
        self.HL = .AfterTheMasterBallText
        # self.PrintText()
        # Jump to .done
        # .saved_silph

        self.HL = .CancelledTheMasterBallText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # .AfterTheMasterBallText

        # 	text_far _SilphCo7FSilphWorkerM2AfterTheMasterBallText

        # 	text_end

        # 

        # .CancelledTheMasterBallText

        # 	text_far _SilphCo7FSilphWorkerM2CancelledMasterBallText

        # 	text_end

        # 

        # LABEL: SilphCo7FSilphWorkerM3Text
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        # Jump to nz, .saved_silph
        self.HL = .ItWouldBeBadText
        # self.PrintText()
        # Jump to .done
        # .saved_silph

        self.HL = .YouChasedOffTeamRocketText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # .ItWouldBeBadText

        # 	text_far _SilphCo7FSilphWorkerM3ItWouldBeBadText

        # 	text_end

        # 

        # .YouChasedOffTeamRocketText

        # 	text_far _SilphCo7FSilphWorkerM3YouChasedOffTeamRocketText

        # 	text_end

        # 

        # LABEL: SilphCo7FSilphWorkerM4Text
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        # Jump to nz, .saved_silph
        self.HL = .ItsReallyDangerousHereText
        # self.PrintText()
        # Jump to .done
        # .saved_silph

        self.HL = .SafeAtLastText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # .ItsReallyDangerousHereText

        # 	text_far _SilphCo7FSilphWorkerM4ItsReallyDangerousHereText

        # 	text_end

        # 

        # .SafeAtLastText

        # 	text_far _SilphCo7FSilphWorkerM4SafeAtLastText

        # 	text_end

        # 

        # LABEL: SilphCo7FRocket1Text
        # 	text_asm

        self.HL = SilphCo7TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo7FRocket1BattleText
        # 	text_far _SilphCo7FRocket1BattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FRocket1EndBattleText
        # 	text_far _SilphCo7FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FRocket1AfterBattleText
        # 	text_far _SilphCo7FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FScientistText
        # 	text_asm

        self.HL = SilphCo7TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo7FScientistBattleText
        # 	text_far _SilphCo7FScientistBattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FScientistEndBattleText
        # 	text_far _SilphCo7FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FScientistAfterBattleText
        # 	text_far _SilphCo7FScientistAfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FRocket2Text
        # 	text_asm

        self.HL = SilphCo7TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo7FRocket2BattleText
        # 	text_far _SilphCo7FRocket2BattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FRocket2EndBattleText
        # 	text_far _SilphCo7FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FRocket2AfterBattleText
        # 	text_far _SilphCo7FRocket2AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FRocket3Text
        # 	text_asm

        self.HL = SilphCo7TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo7FRocket3BattleText
        # 	text_far _SilphCo7FRocket3BattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FRocket3EndBattleText
        # 	text_far _SilphCo7FRocket3EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FRocket3AfterBattleText
        # 	text_far _SilphCo7FRocket3AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo7FRivalText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SilphCo7FRivalText

        # 	text_end

        # 

        # LABEL: SilphCo7FRivalWaitedHereText
        # 	text_far _SilphCo7FRivalWaitedHereText

        # 	text_end

        # 

        # LABEL: SilphCo7FRivalDefeatedText
        # 	text_far _SilphCo7FRivalDefeatedText

        # 	text_end

        # 

        # LABEL: SilphCo7FRivalVictoryText
        # 	text_far _SilphCo7FRivalVictoryText

        # 	text_end

        # 

        # LABEL: SilphCo7FRivalGoodLuckToYouText
        # 	text_far _SilphCo7FRivalGoodLuckToYouText

        # 	text_end


