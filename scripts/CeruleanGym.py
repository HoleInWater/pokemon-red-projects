class Z80_scripts_CeruleanGym:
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
        # LABEL: CeruleanGym_Script
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # self.nz, .LoadNames()
        # self.EnableAutoTextBoxDrawing()
        self.HL = CeruleanGymTrainerHeaders
        self.DE = CeruleanGym_ScriptPointers
        self.A = [wCeruleanGymCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wCeruleanGymCurScript], a

        return
        # 

        # LABEL: .LoadNames
        self.HL = .CityName
        self.DE = .LeaderName
        # Jump to LoadGymLeaderAndCityName
        # 

        # LABEL: .CityName
        # 	db "CERULEAN CITY@"

        # 

        # LABEL: .LeaderName
        # 	db "MISTY@"

        # 

        # LABEL: CeruleanGymResetScripts
        self.A = 0  #  SCRIPT_CERULEANGYM_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wCeruleanGymCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: CeruleanGym_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_CERULEANGYM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_CERULEANGYM_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_CERULEANGYM_END_BATTLE

        # 	dw_const CeruleanGymMistyPostBattleScript,      SCRIPT_CERULEANGYM_MISTY_POST_BATTLE

        # 

        # LABEL: CeruleanGymMistyPostBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, CeruleanGymResetScripts
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 

        # LABEL: CeruleanGymReceiveTM11
        self.A = TEXT_CERULEANGYM_MISTY_CASCADE_BADGE_INFO
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_BEAT_MISTY

        # 	lb bc, TM_BUBBLEBEAM, 1

        # self.GiveItem()
        # Jump to nc, .BagFull
        self.A = TEXT_CERULEANGYM_MISTY_RECEIVED_TM11
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_GOT_TM11

        # Jump to .gymVictory
        # .BagFull

        self.A = TEXT_CERULEANGYM_MISTY_TM11_NO_ROOM
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .gymVictory

        self.HL = wObtainedBadges
        # 	set BIT_CASCADEBADGE, [hl]

        self.HL = wBeatGymFlags
        # 	set BIT_CASCADEBADGE, [hl]

        # 

        # 	; deactivate gym trainers

        # 	SetEvents EVENT_BEAT_CERULEAN_GYM_TRAINER_0, EVENT_BEAT_CERULEAN_GYM_TRAINER_1

        # 

        # Jump to CeruleanGymResetScripts
        # 

        # LABEL: CeruleanGym_TextPointers
        # 	def_text_pointers

        # 	dw_const CeruleanGymMistyText,                 TEXT_CERULEANGYM_MISTY

        # 	dw_const CeruleanGymCooltrainerFText,          TEXT_CERULEANGYM_COOLTRAINER_F

        # 	dw_const CeruleanGymSwimmerText,               TEXT_CERULEANGYM_SWIMMER

        # 	dw_const CeruleanGymGymGuideText,              TEXT_CERULEANGYM_GYM_GUIDE

        # 	dw_const CeruleanGymMistyCascadeBadgeInfoText, TEXT_CERULEANGYM_MISTY_CASCADE_BADGE_INFO

        # 	dw_const CeruleanGymMistyReceivedTM11Text,     TEXT_CERULEANGYM_MISTY_RECEIVED_TM11

        # 	dw_const CeruleanGymMistyTM11NoRoomText,       TEXT_CERULEANGYM_MISTY_TM11_NO_ROOM

        # 

        # LABEL: CeruleanGymTrainerHeaders
        # 	def_trainers 2

        # LABEL: CeruleanGymTrainerHeader0
        # 	trainer EVENT_BEAT_CERULEAN_GYM_TRAINER_0, 3, CeruleanGymBattleText1, CeruleanGymEndBattleText1, CeruleanGymAfterBattleText1

        # LABEL: CeruleanGymTrainerHeader1
        # 	trainer EVENT_BEAT_CERULEAN_GYM_TRAINER_1, 3, CeruleanGymBattleText2, CeruleanGymEndBattleText2, CeruleanGymAfterBattleText2

        # 	db -1 ; end

        # 

        # LABEL: CeruleanGymMistyText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_MISTY

        # Jump to z, .beforeBeat
        # 	CheckEventReuseA EVENT_GOT_TM11

        # Jump to nz, .afterBeat
        # self.z, CeruleanGymReceiveTM11()
        # self.DisableWaitingAfterTextDisplay()
        # Jump to .done
        # .afterBeat

        self.HL = .TM11ExplanationText
        # self.PrintText()
        # Jump to .done
        # .beforeBeat

        self.HL = .PreBattleText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = CeruleanGymMistyReceivedCascadeBadgeText
        self.DE = CeruleanGymMistyReceivedCascadeBadgeText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0x2
        # 	ld [wGymLeaderNo], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = SCRIPT_CERULEANGYM_MISTY_POST_BATTLE
        # 	ld [wCeruleanGymCurScript], a

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .PreBattleText
        # 	text_far _CeruleanGymMistyPreBattleText

        # 	text_end

        # 

        # LABEL: .TM11ExplanationText
        # 	text_far _CeruleanGymMistyTM11ExplanationText

        # 	text_end

        # 

        # LABEL: CeruleanGymMistyCascadeBadgeInfoText
        # 	text_far _CeruleanGymMistyCascadeBadgeInfoText

        # 	text_end

        # 

        # LABEL: CeruleanGymMistyReceivedTM11Text
        # 	text_far _CeruleanGymMistyReceivedTM11Text

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: CeruleanGymMistyTM11NoRoomText
        # 	text_far _CeruleanGymMistyTM11NoRoomText

        # 	text_end

        # 

        # LABEL: CeruleanGymMistyReceivedCascadeBadgeText
        # 	text_far _CeruleanGymMistyReceivedCascadeBadgeText

        # 	sound_get_key_item ; actually plays the second channel of SFX_BALL_POOF due to the wrong music bank being loaded

        # 	text_promptbutton

        # 	text_end

        # 

        # LABEL: CeruleanGymCooltrainerFText
        # 	text_asm

        self.HL = CeruleanGymTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeruleanGymBattleText1
        # 	text_far _CeruleanGymBattleText1

        # 	text_end

        # 

        # LABEL: CeruleanGymEndBattleText1
        # 	text_far _CeruleanGymEndBattleText1

        # 	text_end

        # 

        # LABEL: CeruleanGymAfterBattleText1
        # 	text_far _CeruleanGymAfterBattleText1

        # 	text_end

        # 

        # LABEL: CeruleanGymSwimmerText
        # 	text_asm

        self.HL = CeruleanGymTrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeruleanGymBattleText2
        # 	text_far _CeruleanGymBattleText2

        # 	text_end

        # 

        # LABEL: CeruleanGymEndBattleText2
        # 	text_far _CeruleanGymEndBattleText2

        # 	text_end

        # 

        # LABEL: CeruleanGymAfterBattleText2
        # 	text_far _CeruleanGymAfterBattleText2

        # 	text_end

        # 

        # LABEL: CeruleanGymGymGuideText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_MISTY

        # Jump to nz, .afterBeat
        self.HL = .ChampInMakingText
        # self.PrintText()
        # Jump to .done
        # .afterBeat

        self.HL = .BeatMistyText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .ChampInMakingText
        # 	text_far _CeruleanGymGymGuideChampInMakingText

        # 	text_end

        # 

        # LABEL: .BeatMistyText
        # 	text_far _CeruleanGymGymGuideBeatMistyText

        # 	text_end


