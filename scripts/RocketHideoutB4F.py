class Z80_scripts_RocketHideoutB4F:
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
        # LABEL: RocketHideoutB4F_Script
        # self.RocketHideoutB4FDoorCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = RocketHideout4TrainerHeaders
        self.DE = RocketHideoutB4F_ScriptPointers
        self.A = [wRocketHideoutB4FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRocketHideoutB4FCurScript], a

        return
        # 

        # LABEL: RocketHideoutB4FDoorCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEvent EVENT_ROCKET_HIDEOUT_4_DOOR_UNLOCKED

        # Jump to nz, .door_already_unlocked
        # 	CheckBothEventsSet EVENT_BEAT_ROCKET_HIDEOUT_4_TRAINER_0, EVENT_BEAT_ROCKET_HIDEOUT_4_TRAINER_1, 1

        # Jump to z, .unlock_door
        self.A = 0x2d  #  Door block
        # Jump to .set_block
        # .unlock_door

        self.A = SFX_GO_INSIDE
        # self.PlaySound()
        # 	SetEvent EVENT_ROCKET_HIDEOUT_4_DOOR_UNLOCKED

        # .door_already_unlocked

        self.A = 0xe  #  Floor block
        # .set_block

        # 	ld [wNewTileBlockID], a

        # 	lb bc, 5, 12

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: RocketHideoutB4FSetDefaultScript
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wRocketHideoutB4FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: RocketHideoutB4F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROCKETHIDEOUTB4F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROCKETHIDEOUTB4F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROCKETHIDEOUTB4F_END_BATTLE

        # 	dw_const RocketHideoutB4FBeatGiovanniScript,    SCRIPT_ROCKETHIDEOUTB4F_BEAT_GIOVANNI

        # 

        # LABEL: RocketHideoutB4FBeatGiovanniScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, RocketHideoutB4FSetDefaultScript
        # self.UpdateSprites()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	SetEvent EVENT_BEAT_ROCKET_HIDEOUT_GIOVANNI

        self.A = TEXT_ROCKETHIDEOUTB4F_GIOVANNI_HOPE_WE_MEET_AGAIN
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.GBFadeOutToBlack()
        self.A = HS_ROCKET_HIDEOUT_B4F_GIOVANNI
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_ROCKET_HIDEOUT_B4F_ITEM_4
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        # self.UpdateSprites()
        # self.GBFadeInFromBlack()
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        self.A = SCRIPT_ROCKETHIDEOUTB4F_DEFAULT
        # 	ld [wRocketHideoutB4FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: RocketHideoutB4F_TextPointers
        # 	def_text_pointers

        # 	dw_const RocketHideoutB4FGiovanniText,                TEXT_ROCKETHIDEOUTB4F_GIOVANNI

        # 	dw_const RocketHideoutB4FRocket1Text,                 TEXT_ROCKETHIDEOUTB4F_ROCKET1

        # 	dw_const RocketHideoutB4FRocket2Text,                 TEXT_ROCKETHIDEOUTB4F_ROCKET2

        # 	dw_const RocketHideoutB4FRocket3Text,                 TEXT_ROCKETHIDEOUTB4F_ROCKET3

        # 	dw_const PickUpItemText,                              TEXT_ROCKETHIDEOUTB4F_HP_UP

        # 	dw_const PickUpItemText,                              TEXT_ROCKETHIDEOUTB4F_TM_RAZOR_WIND

        # 	dw_const PickUpItemText,                              TEXT_ROCKETHIDEOUTB4F_IRON

        # 	dw_const PickUpItemText,                              TEXT_ROCKETHIDEOUTB4F_SILPH_SCOPE

        # 	dw_const PickUpItemText,                              TEXT_ROCKETHIDEOUTB4F_LIFT_KEY

        # 	dw_const RocketHideoutB4FGiovanniHopeWeMeetAgainText, TEXT_ROCKETHIDEOUTB4F_GIOVANNI_HOPE_WE_MEET_AGAIN

        # 

        # LABEL: RocketHideout4TrainerHeaders
        # 	def_trainers 2

        # LABEL: RocketHideout4TrainerHeader0
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_4_TRAINER_0, 0, RocketHideoutB4FRocket1BattleText, RocketHideoutB4FRocket1EndBattleText, RocketHideoutB4FRocket1AfterBattleText

        # LABEL: RocketHideout4TrainerHeader1
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_4_TRAINER_1, 0, RocketHideoutB4FRocket2BattleText, RocketHideoutB4FRocket2EndBattleText, RocketHideoutB4FRocket2AfterBattleText

        # LABEL: RocketHideout4TrainerHeader2
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_4_TRAINER_2, 1, RocketHideoutB4FRocket3BattleText, RocketHideoutB4FRocket3EndBattleText, RocketHideoutB4FRocket3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: RocketHideoutB4FGiovanniText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_ROCKET_HIDEOUT_GIOVANNI

        # Jump to nz, .beat_giovanni
        self.HL = .ImpressedYouGotHereText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = .WhatCannotBeText
        self.DE = .WhatCannotBeText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = SCRIPT_ROCKETHIDEOUTB4F_BEAT_GIOVANNI
        # 	ld [wRocketHideoutB4FCurScript], a

        # 	ld [wCurMapScript], a

        # Jump to .done
        # .beat_giovanni

        self.HL = RocketHideoutB4FGiovanniHopeWeMeetAgainText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .ImpressedYouGotHereText
        # 	text_far _RocketHideoutB4FGiovanniImpressedYouGotHereText

        # 	text_end

        # 

        # LABEL: .WhatCannotBeText
        # 	text_far _RocketHideoutB4FGiovanniWhatCannotBeText

        # 	text_end

        # 

        # LABEL: RocketHideoutB4FGiovanniHopeWeMeetAgainText
        # 	text_far _RocketHideoutB4FGiovanniHopeWeMeetAgainText

        # 	text_end

        # 

        # LABEL: RocketHideoutB4FRocket1Text
        # 	text_asm

        self.HL = RocketHideout4TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB4FRocket1BattleText
        # 	text_far _RocketHideoutB4FRocket1BattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB4FRocket1EndBattleText
        # 	text_far _RocketHideoutB4FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB4FRocket1AfterBattleText
        # 	text_far _RocketHideoutB4FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB4FRocket2Text
        # 	text_asm

        self.HL = RocketHideout4TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB4FRocket2BattleText
        # 	text_far _RocketHideoutB4FRocket2BattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB4FRocket2EndBattleText
        # 	text_far _RocketHideoutB4FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB4FRocket2AfterBattleText
        # 	text_far _RocketHideoutB4FRocket2AfterBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB4FRocket3Text
        # 	text_asm

        self.HL = RocketHideout4TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB4FRocket3BattleText
        # 	text_far _RocketHideoutB4FRocket3BattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB4FRocket3EndBattleText
        # 	text_far _RocketHideoutB4FRocket3EndBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB4FRocket3AfterBattleText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # 	CheckAndSetEvent EVENT_ROCKET_DROPPED_LIFT_KEY

        # Jump to nz, .done
        self.A = HS_ROCKET_HIDEOUT_B4F_ITEM_5
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _RocketHideoutB4FRocket3AfterBattleText

        # 	text_end


