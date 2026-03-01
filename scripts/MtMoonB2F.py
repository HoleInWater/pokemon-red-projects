class Z80_scripts_MtMoonB2F:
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
        # LABEL: MtMoonB2F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = MtMoon3TrainerHeaders
        self.DE = MtMoonB2F_ScriptPointers
        self.A = [wMtMoonB2FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wMtMoonB2FCurScript], a

        # 	CheckEvent EVENT_BEAT_MT_MOON_EXIT_SUPER_NERD

        # 	ret z

        self.HL = MtMoonB2FFossilAreaCoords
        # self.ArePlayerCoordsInArray()
        # Jump to nc, .enable_battles
        self.HL = wStatusFlags4
        # 	set BIT_NO_BATTLES, [hl]

        return
        # .enable_battles

        self.HL = wStatusFlags4
        # 	res BIT_NO_BATTLES, [hl]

        return
        # 

        # LABEL: MtMoonB2FFossilAreaCoords
        # 	dbmapcoord 11,  5

        # 	dbmapcoord 12,  5

        # 	dbmapcoord 13,  5

        # 	dbmapcoord 14,  5

        # 	dbmapcoord 11,  6

        # 	dbmapcoord 12,  6

        # 	dbmapcoord 13,  6

        # 	dbmapcoord 14,  6

        # 	dbmapcoord 11,  7

        # 	dbmapcoord 12,  7

        # 	dbmapcoord 13,  7

        # 	dbmapcoord 14,  7

        # 	dbmapcoord 11,  8

        # 	dbmapcoord 12,  8

        # 	dbmapcoord 13,  8

        # 	dbmapcoord 14,  8

        # 	db -1 ; end

        # 

        # LABEL: MtMoonB2FResetScripts
        self.A = 0  #  SCRIPT_MTMOONB2F_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wMtMoonB2FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: MtMoonB2F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const MtMoonB2FDefaultScript,                   SCRIPT_MTMOONB2F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle,    SCRIPT_MTMOONB2F_START_BATTLE

        # 	dw_const EndTrainerBattle,                         SCRIPT_MTMOONB2F_END_BATTLE

        # 	dw_const MtMoonB2FDefeatedSuperNerdScript,         SCRIPT_MTMOONB2F_DEFEATED_SUPER_NERD

        # 	dw_const MtMoonB2FMoveSuperNerdScript,             SCRIPT_MTMOONB2F_MOVE_SUPER_NERD

        # 	dw_const MtMoonB2FSuperNerdTakesOtherFossilScript, SCRIPT_MTMOONB2F_SUPER_NERD_TAKES_OTHER_FOSSIL

        # 

        # LABEL: MtMoonB2FDefaultScript
        # 	CheckEvent EVENT_BEAT_MT_MOON_EXIT_SUPER_NERD

        # Jump to nz, MtMoonB2FCheckGotAFossil
        self.A = [wYCoord]
        # Compare A with 8
        # Jump to nz, MtMoonB2FCheckGotAFossil
        self.A = [wXCoord]
        # Compare A with 13
        # Jump to nz, MtMoonB2FCheckGotAFossil
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = TEXT_MTMOONB2F_SUPER_NERD
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: MtMoonB2FCheckGotAFossil
        # 	CheckEitherEventSet EVENT_GOT_DOME_FOSSIL, EVENT_GOT_HELIX_FOSSIL

        # Jump to z, CheckFightingMapTrainers
        return
        # 

        # LABEL: MtMoonB2FDefeatedSuperNerdScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, MtMoonB2FResetScripts
        # self.UpdateSprites()
        # self.Delay3()
        # 	SetEvent EVENT_BEAT_MT_MOON_EXIT_SUPER_NERD

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_MTMOONB2F_DEFAULT
        # 	ld [wMtMoonB2FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: MtMoonB2FMoveSuperNerdScript
        self.A = MTMOONB2F_SUPER_NERD
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.HL = MtMoonB2FPlayerNearDomeFossilCoords
        # self.ArePlayerCoordsInArray()
        # Jump to c, .player_near_dome_fossil
        self.HL = MtMoonB2FPlayerNearHelixFossilCoords
        # self.ArePlayerCoordsInArray()
        # Jump to nc, CheckFightingMapTrainers
        self.DE = MtMoon3FSuperNerdMoveUpMovementData
        # Jump to .continue
        # .player_near_dome_fossil

        self.DE = MtMoon3FSuperNerdMoveRightMovementData
        # .continue

        self.A = MTMOONB2F_SUPER_NERD
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = SCRIPT_MTMOONB2F_SUPER_NERD_TAKES_OTHER_FOSSIL
        # 	ld [wMtMoonB2FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: MtMoonB2FPlayerNearDomeFossilCoords
        # 	dbmapcoord 12,  7

        # 	dbmapcoord 11,  6

        # 	dbmapcoord 12,  5

        # 	db -1 ; end

        # 

        # LABEL: MtMoonB2FPlayerNearHelixFossilCoords
        # 	dbmapcoord 13,  7

        # 	dbmapcoord 14,  6

        # 	dbmapcoord 14,  5

        # 	db -1 ; end

        # 

        # LABEL: MtMoon3FSuperNerdMoveRightMovementData
        # 	db NPC_MOVEMENT_RIGHT

        # LABEL: MtMoon3FSuperNerdMoveUpMovementData
        # 	db NPC_MOVEMENT_UP

        # 	db -1 ; end

        # 

        # LABEL: MtMoonB2FSuperNerdTakesOtherFossilScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.A = TEXT_MTMOONB2F_SUPER_NERD_THEN_THIS_IS_MINE
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	CheckEvent EVENT_GOT_DOME_FOSSIL

        # Jump to z, .got_dome_fossil
        self.A = HS_MT_MOON_B2F_FOSSIL_2
        # Jump to .continue
        # .got_dome_fossil

        self.A = HS_MT_MOON_B2F_FOSSIL_1
        # .continue

        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_MTMOONB2F_DEFAULT
        # 	ld [wMtMoonB2FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: MtMoonB2F_TextPointers
        # 	def_text_pointers

        # 	dw_const MtMoonB2FSuperNerdText,               TEXT_MTMOONB2F_SUPER_NERD

        # 	dw_const MtMoonB2FRocket1Text,                 TEXT_MTMOONB2F_ROCKET1

        # 	dw_const MtMoonB2FRocket2Text,                 TEXT_MTMOONB2F_ROCKET2

        # 	dw_const MtMoonB2FRocket3Text,                 TEXT_MTMOONB2F_ROCKET3

        # 	dw_const MtMoonB2FRocket4Text,                 TEXT_MTMOONB2F_ROCKET4

        # 	dw_const MtMoonB2FDomeFossilText,              TEXT_MTMOONB2F_DOME_FOSSIL

        # 	dw_const MtMoonB2FHelixFossilText,             TEXT_MTMOONB2F_HELIX_FOSSIL

        # 	dw_const PickUpItemText,                       TEXT_MTMOONB2F_HP_UP

        # 	dw_const PickUpItemText,                       TEXT_MTMOONB2F_TM_MEGA_PUNCH

        # 	dw_const MtMoonB2FSuperNerdThenThisIsMineText, TEXT_MTMOONB2F_SUPER_NERD_THEN_THIS_IS_MINE

        # 

        # LABEL: MtMoon3TrainerHeaders
        # 	def_trainers 2

        # LABEL: MtMoon3TrainerHeader0
        # 	trainer EVENT_BEAT_MT_MOON_3_TRAINER_0, 4, MtMoonB2FRocket1BattleText, MtMoonB2FRocket1EndBattleText, MtMoonB2FRocket1AfterBattleText

        # LABEL: MtMoon3TrainerHeader1
        # 	trainer EVENT_BEAT_MT_MOON_3_TRAINER_1, 4, MtMoonB2FRocket2BattleText, MtMoonB2FRocket2EndBattleText, MtMoonB2FRocket2AfterBattleText

        # LABEL: MtMoon3TrainerHeader2
        # 	trainer EVENT_BEAT_MT_MOON_3_TRAINER_2, 4, MtMoonB2FRocket3BattleText, MtMoonB2FRocket3EndBattleText, MtMoonB2FRocket3AfterBattleText

        # LABEL: MtMoon3TrainerHeader3
        # 	trainer EVENT_BEAT_MT_MOON_3_TRAINER_3, 4, MtMoonB2FRocket4BattleText, MtMoonB2FRocket4EndBattleText, MtMoonB2FRocket4AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: MtMoonB2FSuperNerdText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_MT_MOON_EXIT_SUPER_NERD

        # Jump to z, .beat_super_nerd
        # 	CheckEitherEventSet EVENT_GOT_DOME_FOSSIL, EVENT_GOT_HELIX_FOSSIL, 1

        # Jump to nz, .got_a_fossil
        self.HL = MtMoonB2fSuperNerdEachTakeOneText
        # self.PrintText()
        # Jump to .done
        # .beat_super_nerd

        self.HL = MtMoonB2FSuperNerdTheyreBothMineText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = MtMoonB2FSuperNerdOkIllShareText
        self.DE = MtMoonB2FSuperNerdOkIllShareText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = SCRIPT_MTMOONB2F_DEFEATED_SUPER_NERD
        # 	ld [wMtMoonB2FCurScript], a

        # 	ld [wCurMapScript], a

        # Jump to .done
        # .got_a_fossil

        self.HL = MtMoonB2FSuperNerdTheresAPokemonLabText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoonB2FRocket1Text
        # 	text_asm

        self.HL = MtMoon3TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoonB2FRocket2Text
        # 	text_asm

        self.HL = MtMoon3TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoonB2FRocket3Text
        # 	text_asm

        self.HL = MtMoon3TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoonB2FRocket4Text
        # 	text_asm

        self.HL = MtMoon3TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoonB2FDomeFossilText
        # 	text_asm

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = .YouWantText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .done
        # 	lb bc, DOME_FOSSIL, 1

        # self.GiveItem()
        # Jump to nc, MtMoonB2FYouHaveNoRoomText
        # self.MtMoonB2FReceivedFossilText()
        self.A = HS_MT_MOON_B2F_FOSSIL_1
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # 	SetEvent EVENT_GOT_DOME_FOSSIL

        self.A = SCRIPT_MTMOONB2F_MOVE_SUPER_NERD
        # 	ld [wMtMoonB2FCurScript], a

        # 	ld [wCurMapScript], a

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .YouWantText
        # 	text_far _MtMoonB2FDomeFossilYouWantText

        # 	text_end

        # 

        # LABEL: MtMoonB2FHelixFossilText
        # 	text_asm

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = .YouWantText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .done
        # 	lb bc, HELIX_FOSSIL, 1

        # self.GiveItem()
        # Jump to nc, MtMoonB2FYouHaveNoRoomText
        # self.MtMoonB2FReceivedFossilText()
        self.A = HS_MT_MOON_B2F_FOSSIL_2
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # 	SetEvent EVENT_GOT_HELIX_FOSSIL

        self.A = SCRIPT_MTMOONB2F_MOVE_SUPER_NERD
        # 	ld [wMtMoonB2FCurScript], a

        # 	ld [wCurMapScript], a

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .YouWantText
        # 	text_far _MtMoonB2FHelixFossilYouWantText

        # 	text_end

        # 

        # LABEL: MtMoonB2FReceivedFossilText
        self.HL = .Text
        # Jump to PrintText
        # 

        # LABEL: .Text
        # 	text_far _MtMoonB2FReceivedFossilText

        # 	sound_get_key_item

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: MtMoonB2FYouHaveNoRoomText
        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _MtMoonB2FYouHaveNoRoomText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: MtMoonB2FSuperNerdTheyreBothMineText
        # 	text_far _MtMoonB2FSuperNerdTheyreBothMineText

        # 	text_end

        # 

        # LABEL: MtMoonB2FSuperNerdOkIllShareText
        # 	text_far _MtMoonB2FSuperNerdOkIllShareText

        # 	text_end

        # 

        # LABEL: MtMoonB2fSuperNerdEachTakeOneText
        # 	text_far _MtMoonB2fSuperNerdEachTakeOneText

        # 	text_end

        # 

        # LABEL: MtMoonB2FSuperNerdTheresAPokemonLabText
        # 	text_far _MtMoonB2FSuperNerdTheresAPokemonLabText

        # 	text_end

        # 

        # LABEL: MtMoonB2FSuperNerdThenThisIsMineText
        # 	text_far _MtMoonB2FSuperNerdThenThisIsMineText

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket1BattleText
        # 	text_far _MtMoonB2FRocket1BattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket1EndBattleText
        # 	text_far _MtMoonB2FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket1AfterBattleText
        # 	text_far _MtMoonB2FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket2BattleText
        # 	text_far _MtMoonB2FRocket2BattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket2EndBattleText
        # 	text_far _MtMoonB2FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket2AfterBattleText
        # 	text_far _MtMoonB2FRocket2AfterBattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket3BattleText
        # 	text_far _MtMoonB2FRocket3BattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket3EndBattleText
        # 	text_far _MtMoonB2FRocket3EndBattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket3AfterBattleText
        # 	text_far _MtMoonB2FRocket3AfterBattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket4BattleText
        # 	text_far _MtMoonB2FRocket4BattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket4EndBattleText
        # 	text_far _MtMoonB2FRocket4EndBattleText

        # 	text_end

        # 

        # LABEL: MtMoonB2FRocket4AfterBattleText
        # 	text_far _MtMoonB2FRocket4AfterBattleText

        # 	text_end


