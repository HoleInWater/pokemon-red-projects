class Z80_scripts_CinnabarGym:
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
        # LABEL: CinnabarGym_Script
        # self.CinnabarGymSetMapAndTiles()
        # self.EnableAutoTextBoxDrawing()
        self.HL = CinnabarGym_ScriptPointers
        self.A = [wCinnabarGymCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: CinnabarGymSetMapAndTiles
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # Stack operation: push hl
        # self.nz, .LoadNames()
        # Stack operation: pop hl
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # self.nz, UpdateCinnabarGymGateTileBlocks()
        # 	ResetEvent EVENT_2A7

        return
        # 

        # LABEL: .LoadNames
        self.HL = .CityName
        self.DE = .LeaderName
        # Jump to LoadGymLeaderAndCityName
        # 

        # LABEL: .CityName
        # 	db "CINNABAR ISLAND@"

        # 

        # LABEL: .LeaderName
        # 	db "BLAINE@"

        # 

        # LABEL: CinnabarGymResetScripts
        self.A = 0  #  SCRIPT_CINNABARGYM_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wCinnabarGymCurScript], a

        # 	ld [wCurMapScript], a

        # 	ld [wOpponentAfterWrongAnswer], a

        return
        # 

        # LABEL: CinnabarGymSetTrainerHeader
        # 	ldh a, [hTextID]

        # 	ld [wTrainerHeaderFlagBit], a

        return
        # 

        # LABEL: CinnabarGym_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CinnabarGymDefaultScript,          SCRIPT_CINNABARGYM_DEFAULT

        # 	dw_const CinnabarGymGetOpponentTextScript,  SCRIPT_CINNABARGYM_GET_OPPONENT_TEXT

        # 	dw_const CinnabarGymOpenGateScript,         SCRIPT_CINNABARGYM_OPEN_GATE

        # 	dw_const CinnabarGymBlainePostBattleScript, SCRIPT_CINNABARGYM_BLAINE_POST_BATTLE

        # 

        # LABEL: CinnabarGymDefaultScript
        self.A = [wOpponentAfterWrongAnswer]
        self.A = self.A & self.A
        # 	ret z

        # 	ldh [hSpriteIndex], a

        # Compare A with CINNABARGYM_SUPER_NERD3
        # Jump to nz, .not_super_nerd3
        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerMovingDirection], a

        self.DE = MovementNpcToLeftAndUp
        # Jump to .MoveSprite
        # .not_super_nerd3

        self.DE = MovementNpcToLeft
        self.A = PLAYER_DIR_RIGHT
        # 	ld [wPlayerMovingDirection], a

        # .MoveSprite

        # self.MoveSprite()
        self.A = SCRIPT_CINNABARGYM_GET_OPPONENT_TEXT
        # 	ld [wCinnabarGymCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: MovementNpcToLeftAndUp
        # 	db NPC_MOVEMENT_LEFT

        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # LABEL: MovementNpcToLeft
        # 	db NPC_MOVEMENT_LEFT

        # 	db -1 ; end

        # 

        # LABEL: CinnabarGymGetOpponentTextScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = [wOpponentAfterWrongAnswer]
        # 	ld [wTrainerHeaderFlagBit], a

        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: CinnabarGymFlagAction
        # 	predef_jump FlagActionPredef

        # 

        # LABEL: CinnabarGymOpenGateScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, CinnabarGymResetScripts
        self.A = [wTrainerHeaderFlagBit]
        # 	ldh [hGymGateIndex], a

        # 	AdjustEventBit EVENT_BEAT_CINNABAR_GYM_TRAINER_0, 2

        self.C = self.A
        self.B = FLAG_TEST
        # 	EventFlagAddress hl, EVENT_BEAT_CINNABAR_GYM_TRAINER_0

        # self.CinnabarGymFlagAction()
        self.A = self.C
        self.A = self.A & self.A
        # Jump to nz, .no_sound
        # self.WaitForSoundToFinish()
        self.A = SFX_GO_INSIDE
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # .no_sound

        self.A = [wTrainerHeaderFlagBit]
        # 	ldh [hGymGateIndex], a

        # 	AdjustEventBit EVENT_BEAT_CINNABAR_GYM_TRAINER_0, 2

        self.C = self.A
        self.B = FLAG_SET
        # 	EventFlagAddress hl, EVENT_BEAT_CINNABAR_GYM_TRAINER_0

        # self.CinnabarGymFlagAction()
        self.A = [wTrainerHeaderFlagBit]
        self.A = (self.A - $2) & 0xFF
        # 	AdjustEventBit EVENT_CINNABAR_GYM_GATE0_UNLOCKED, 0

        self.C = self.A
        self.B = FLAG_SET
        # 	EventFlagAddress hl, EVENT_CINNABAR_GYM_GATE0_UNLOCKED

        # self.CinnabarGymFlagAction()
        # self.UpdateCinnabarGymGateTileBlocks()
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wOpponentAfterWrongAnswer], a

        self.A = SCRIPT_CINNABARGYM_DEFAULT
        # 	ld [wCinnabarGymCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: CinnabarGymBlainePostBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, CinnabarGymResetScripts
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # ; fallthrough

        # LABEL: CinnabarGymReceiveTM38
        self.A = TEXT_CINNABARGYM_BLAINE_VOLCANO_BADGE_INFO
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_BEAT_BLAINE

        # 	lb bc, TM_FIRE_BLAST, 1

        # self.GiveItem()
        # Jump to nc, .BagFull
        self.A = TEXT_CINNABARGYM_BLAINE_RECEIVED_TM38
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_GOT_TM38

        # Jump to .gymVictory
        # .BagFull

        self.A = TEXT_CINNABARGYM_BLAINE_TM38_NO_ROOM
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .gymVictory

        self.HL = wObtainedBadges
        # 	set BIT_VOLCANOBADGE, [hl]

        self.HL = wBeatGymFlags
        # 	set BIT_VOLCANOBADGE, [hl]

        # 

        # 	; deactivate gym trainers

        # 	SetEventRange EVENT_BEAT_CINNABAR_GYM_TRAINER_0, EVENT_BEAT_CINNABAR_GYM_TRAINER_6

        # 

        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        # 

        # Jump to CinnabarGymResetScripts
        # 

        # LABEL: CinnabarGym_TextPointers
        # 	def_text_pointers

        # 	dw_const CinnabarGymBlaineText,                 TEXT_CINNABARGYM_BLAINE

        # 	dw_const CinnabarGymSuperNerd1,                 TEXT_CINNABARGYM_SUPER_NERD1

        # 	dw_const CinnabarGymSuperNerd2,                 TEXT_CINNABARGYM_SUPER_NERD2

        # 	dw_const CinnabarGymSuperNerd3,                 TEXT_CINNABARGYM_SUPER_NERD3

        # 	dw_const CinnabarGymSuperNerd4,                 TEXT_CINNABARGYM_SUPER_NERD4

        # 	dw_const CinnabarGymSuperNerd5,                 TEXT_CINNABARGYM_SUPER_NERD5

        # 	dw_const CinnabarGymSuperNerd6,                 TEXT_CINNABARGYM_SUPER_NERD6

        # 	dw_const CinnabarGymSuperNerd7,                 TEXT_CINNABARGYM_SUPER_NERD7

        # 	dw_const CinnabarGymGymGuideText,               TEXT_CINNABARGYM_GYM_GUIDE

        # 	dw_const CinnabarGymBlaineVolcanoBadgeInfoText, TEXT_CINNABARGYM_BLAINE_VOLCANO_BADGE_INFO

        # 	dw_const CinnabarGymBlaineReceivedTM38Text,     TEXT_CINNABARGYM_BLAINE_RECEIVED_TM38

        # 	dw_const CinnabarGymBlaineTM38NoRoomText,       TEXT_CINNABARGYM_BLAINE_TM38_NO_ROOM

        # 

        # LABEL: CinnabarGymStartBattleScript
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.A = [wSpriteIndex]
        # Compare A with CINNABARGYM_BLAINE
        # Jump to z, .blaine
        self.A = SCRIPT_CINNABARGYM_OPEN_GATE
        # Jump to .not_blaine
        # .blaine

        self.A = SCRIPT_CINNABARGYM_BLAINE_POST_BATTLE
        # .not_blaine

        # 	ld [wCinnabarGymCurScript], a

        # 	ld [wCurMapScript], a

        # Jump to TextScriptEnd
        # 

        # LABEL: CinnabarGymBlaineText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_BLAINE

        # Jump to z, .beforeBeat
        # 	CheckEventReuseA EVENT_GOT_TM38

        # Jump to nz, .afterBeat
        # self.z, CinnabarGymReceiveTM38()
        # self.DisableWaitingAfterTextDisplay()
        # Jump to TextScriptEnd
        # .afterBeat

        self.HL = .PostBattleAdviceText
        # self.PrintText()
        # Jump to TextScriptEnd
        # .beforeBeat

        self.HL = .PreBattleText
        # self.PrintText()
        self.HL = .ReceivedVolcanoBadgeText
        self.DE = .ReceivedVolcanoBadgeText
        # self.SaveEndBattleTextPointers()
        self.A = 0x7
        # 	ld [wGymLeaderNo], a

        # Jump to CinnabarGymStartBattleScript
        # 

        # LABEL: .PreBattleText
        # 	text_far _CinnabarGymBlainePreBattleText

        # 	text_end

        # 

        # LABEL: .ReceivedVolcanoBadgeText
        # 	text_far _CinnabarGymBlaineReceivedVolcanoBadgeText

        # 	sound_get_key_item ; actually plays the second channel of SFX_BALL_POOF due to the wrong music bank being loaded

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: .PostBattleAdviceText
        # 	text_far _CinnabarGymBlainePostBattleAdviceText

        # 	text_end

        # 

        # LABEL: CinnabarGymBlaineVolcanoBadgeInfoText
        # 	text_far _CinnabarGymBlaineVolcanoBadgeInfoText

        # 	text_end

        # 

        # LABEL: CinnabarGymBlaineReceivedTM38Text
        # 	text_far _CinnabarGymBlaineReceivedTM38Text

        # 	sound_get_item_1

        # 	text_far _CinnabarGymBlaineTM38ExplanationText

        # 	text_end

        # 

        # LABEL: CinnabarGymBlaineTM38NoRoomText
        # 	text_far _CinnabarGymBlaineTM38NoRoomText

        # 	text_end

        # 

        # LABEL: CinnabarGymSuperNerd1
        # 	text_asm

        # self.CinnabarGymSetTrainerHeader()
        # 	CheckEvent EVENT_BEAT_CINNABAR_GYM_TRAINER_0

        # Jump to nz, .defeated
        self.HL = .BattleText
        # self.PrintText()
        self.HL = .EndBattleText
        self.DE = .EndBattleText
        # self.SaveEndBattleTextPointers()
        # Jump to CinnabarGymStartBattleScript
        # .defeated

        self.HL = .AfterBattleText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .BattleText
        # 	text_far _CinnabarGymSuperNerd1BattleText

        # 	text_end

        # 

        # LABEL: .EndBattleText
        # 	text_far _CinnabarGymSuperNerd1EndBattleText

        # 	text_end

        # 

        # LABEL: .AfterBattleText
        # 	text_far _CinnabarGymSuperNerd1AfterBattleText

        # 	text_end

        # 

        # LABEL: CinnabarGymSuperNerd2
        # 	text_asm

        # self.CinnabarGymSetTrainerHeader()
        # 	CheckEvent EVENT_BEAT_CINNABAR_GYM_TRAINER_1

        # Jump to nz, .defeated
        self.HL = .BattleText
        # self.PrintText()
        self.HL = .EndBattleText
        self.DE = .EndBattleText
        # self.SaveEndBattleTextPointers()
        # Jump to CinnabarGymStartBattleScript
        # .defeated

        self.HL = .AfterBattleText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .BattleText
        # 	text_far _CinnabarGymSuperNerd2BattleText

        # 	text_end

        # 

        # LABEL: .EndBattleText
        # 	text_far _CinnabarGymSuperNerd2EndBattleText

        # 	text_end

        # 

        # LABEL: .AfterBattleText
        # 	text_far _CinnabarGymSuperNerd2AfterBattleText

        # 	text_end

        # 

        # LABEL: CinnabarGymSuperNerd3
        # 	text_asm

        # self.CinnabarGymSetTrainerHeader()
        # 	CheckEvent EVENT_BEAT_CINNABAR_GYM_TRAINER_2

        # Jump to nz, .defeated
        self.HL = .BattleText
        # self.PrintText()
        self.HL = .EndBattleText
        self.DE = .EndBattleText
        # self.SaveEndBattleTextPointers()
        # Jump to CinnabarGymStartBattleScript
        # .defeated

        self.HL = .AfterBattleText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .BattleText
        # 	text_far _CinnabarGymSuperNerd3BattleText

        # 	text_end

        # 

        # LABEL: .EndBattleText
        # 	text_far _CinnabarGymSuperNerd3EndBattleText

        # 	text_end

        # 

        # LABEL: .AfterBattleText
        # 	text_far _CinnabarGymSuperNerd3AfterBattleText

        # 	text_end

        # 

        # LABEL: CinnabarGymSuperNerd4
        # 	text_asm

        # self.CinnabarGymSetTrainerHeader()
        # 	CheckEvent EVENT_BEAT_CINNABAR_GYM_TRAINER_3

        # Jump to nz, .defeated
        self.HL = .BattleText
        # self.PrintText()
        self.HL = .EndBattleText
        self.DE = .EndBattleText
        # self.SaveEndBattleTextPointers()
        # Jump to CinnabarGymStartBattleScript
        # .defeated

        self.HL = .AfterBattleText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .BattleText
        # 	text_far _CinnabarGymSuperNerd4BattleText

        # 	text_end

        # 

        # LABEL: .EndBattleText
        # 	text_far _CinnabarGymSuperNerd4EndBattleText

        # 	text_end

        # 

        # LABEL: .AfterBattleText
        # 	text_far _CinnabarGymSuperNerd4AfterBattleText

        # 	text_end

        # 

        # LABEL: CinnabarGymSuperNerd5
        # 	text_asm

        # self.CinnabarGymSetTrainerHeader()
        # 	CheckEvent EVENT_BEAT_CINNABAR_GYM_TRAINER_4

        # Jump to nz, .defeated
        self.HL = .BattleText
        # self.PrintText()
        self.HL = .EndBattleText
        self.DE = .EndBattleText
        # self.SaveEndBattleTextPointers()
        # Jump to CinnabarGymStartBattleScript
        # .defeated

        self.HL = .AfterBattleText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .BattleText
        # 	text_far _CinnabarGymSuperNerd5BattleText

        # 	text_end

        # 

        # LABEL: .EndBattleText
        # 	text_far _CinnabarGymSuperNerd5EndBattleText

        # 	text_end

        # 

        # LABEL: .AfterBattleText
        # 	text_far _CinnabarGymSuperNerd5AfterBattleText

        # 	text_end

        # 

        # LABEL: CinnabarGymSuperNerd6
        # 	text_asm

        # self.CinnabarGymSetTrainerHeader()
        # 	CheckEvent EVENT_BEAT_CINNABAR_GYM_TRAINER_5

        # Jump to nz, .defeated
        self.HL = .BattleText
        # self.PrintText()
        self.HL = .EndBattleText
        self.DE = .EndBattleText
        # self.SaveEndBattleTextPointers()
        # Jump to CinnabarGymStartBattleScript
        # .defeated

        self.HL = .AfterBattleText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .BattleText
        # 	text_far _CinnabarGymSuperNerd6BattleText

        # 	text_end

        # 

        # LABEL: .EndBattleText
        # 	text_far _CinnabarGymSuperNerd6EndBattleText

        # 	text_end

        # 

        # LABEL: .AfterBattleText
        # 	text_far _CinnabarGymSuperNerd6AfterBattleText

        # 	text_end

        # 

        # LABEL: CinnabarGymSuperNerd7
        # 	text_asm

        # self.CinnabarGymSetTrainerHeader()
        # 	CheckEvent EVENT_BEAT_CINNABAR_GYM_TRAINER_6

        # Jump to nz, .defeated
        self.HL = .BattleText
        # self.PrintText()
        self.HL = .EndBattleText
        self.DE = .EndBattleText
        # self.SaveEndBattleTextPointers()
        # Jump to CinnabarGymStartBattleScript
        # .defeated

        self.HL = .AfterBattleText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .BattleText
        # 	text_far _CinnabarGymSuperNerd7BattleText

        # 	text_end

        # 

        # LABEL: .EndBattleText
        # 	text_far _CinnabarGymSuperNerd7EndBattleText

        # 	text_end

        # 

        # LABEL: .AfterBattleText
        # 	text_far _CinnabarGymSuperNerd7AfterBattleText

        # 	text_end

        # 

        # LABEL: CinnabarGymGymGuideText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_BLAINE

        # Jump to nz, .afterBeat
        self.HL = .ChampInMakingText
        # Jump to .done
        # .afterBeat

        self.HL = .BeatBlaineText
        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .ChampInMakingText
        # 	text_far _CinnabarGymGymGuideChampInMakingText

        # 	text_end

        # 

        # LABEL: .BeatBlaineText
        # 	text_far _CinnabarGymGymGuideBeatBlaineText

        # 	text_end


