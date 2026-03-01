class Z80_scripts_CeladonGym:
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
        # LABEL: CeladonGym_Script
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # self.nz, .LoadNames()
        # self.EnableAutoTextBoxDrawing()
        self.HL = CeladonGymTrainerHeaders
        self.DE = CeladonGym_ScriptPointers
        self.A = [wCeladonGymCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wCeladonGymCurScript], a

        return
        # 

        # LABEL: .LoadNames
        self.HL = .CityName
        self.DE = .LeaderName
        # Jump to LoadGymLeaderAndCityName
        # 

        # LABEL: .CityName
        # 	db "CELADON CITY@"

        # 

        # LABEL: .LeaderName
        # 	db "ERIKA@"

        # 

        # LABEL: CeladonGymResetScripts
        self.A = 0  #  SCRIPT_CELADONGYM_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wCeladonGymCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: CeladonGym_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_CELADONGYM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_CELADONGYM_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_CELADONGYM_END_BATTLE

        # 	dw_const CeladonGymErikaPostBattleScript,       SCRIPT_CELADONGYM_ERIKA_POST_BATTLE

        # 

        # LABEL: CeladonGymErikaPostBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, CeladonGymResetScripts
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 

        # LABEL: CeladonGymReceiveTM21
        self.A = TEXT_CELADONGYM_RAINBOWBADGE_INFO
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_BEAT_ERIKA

        # 	lb bc, TM_MEGA_DRAIN, 1

        # self.GiveItem()
        # Jump to nc, .BagFull
        self.A = TEXT_CELADONGYM_RECEIVED_TM21
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_GOT_TM21

        # Jump to .gymVictory
        # .BagFull

        self.A = TEXT_CELADONGYM_TM21_NO_ROOM
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .gymVictory

        self.HL = wObtainedBadges
        # 	set BIT_RAINBOWBADGE, [hl]

        self.HL = wBeatGymFlags
        # 	set BIT_RAINBOWBADGE, [hl]

        # 

        # 	; deactivate gym trainers

        # 	SetEventRange EVENT_BEAT_CELADON_GYM_TRAINER_0, EVENT_BEAT_CELADON_GYM_TRAINER_6

        # 

        # Jump to CeladonGymResetScripts
        # 

        # LABEL: CeladonGym_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonGymErikaText,            TEXT_CELADONGYM_ERIKA

        # 	dw_const CeladonGymCooltrainerF1Text,    TEXT_CELADONGYM_COOLTRAINER_F1

        # 	dw_const CeladonGymBeauty1Text,          TEXT_CELADONGYM_BEAUTY1

        # 	dw_const CeladonGymCooltrainerF2Text,    TEXT_CELADONGYM_COOLTRAINER_F2

        # 	dw_const CeladonGymBeauty2Text,          TEXT_CELADONGYM_BEAUTY2

        # 	dw_const CeladonGymCooltrainerF3Text,    TEXT_CELADONGYM_COOLTRAINER_F3

        # 	dw_const CeladonGymBeauty3Text,          TEXT_CELADONGYM_BEAUTY3

        # 	dw_const CeladonGymCooltrainerF4Text,    TEXT_CELADONGYM_COOLTRAINER_F4

        # 	dw_const CeladonGymRainbowBadgeInfoText, TEXT_CELADONGYM_RAINBOWBADGE_INFO

        # 	dw_const CeladonGymReceivedTM21Text,     TEXT_CELADONGYM_RECEIVED_TM21

        # 	dw_const CeladonGymTM21NoRoomText,       TEXT_CELADONGYM_TM21_NO_ROOM

        # 

        # LABEL: CeladonGymTrainerHeaders
        # 	def_trainers 2

        # LABEL: CeladonGymTrainerHeader0
        # 	trainer EVENT_BEAT_CELADON_GYM_TRAINER_0, 2, CeladonGymBattleText2, CeladonGymEndBattleText2, CeladonGymAfterBattleText2

        # LABEL: CeladonGymTrainerHeader1
        # 	trainer EVENT_BEAT_CELADON_GYM_TRAINER_1, 2, CeladonGymBattleText3, CeladonGymEndBattleText3, CeladonGymAfterBattleText3

        # LABEL: CeladonGymTrainerHeader2
        # 	trainer EVENT_BEAT_CELADON_GYM_TRAINER_2, 4, CeladonGymBattleText4, CeladonGymEndBattleText4, CeladonGymAfterBattleText4

        # LABEL: CeladonGymTrainerHeader3
        # 	trainer EVENT_BEAT_CELADON_GYM_TRAINER_3, 4, CeladonGymBattleText5, CeladonGymEndBattleText5, CeladonGymAfterBattleText5

        # LABEL: CeladonGymTrainerHeader4
        # 	trainer EVENT_BEAT_CELADON_GYM_TRAINER_4, 2, CeladonGymBattleText6, CeladonGymEndBattleText6, CeladonGymAfterBattleText6

        # LABEL: CeladonGymTrainerHeader5
        # 	trainer EVENT_BEAT_CELADON_GYM_TRAINER_5, 2, CeladonGymBattleText7, CeladonGymEndBattleText7, CeladonGymAfterBattleText7

        # LABEL: CeladonGymTrainerHeader6
        # 	trainer EVENT_BEAT_CELADON_GYM_TRAINER_6, 3, CeladonGymBattleText8, CeladonGymEndBattleText8, CeladonGymAfterBattleText8

        # 	db -1 ; end

        # 

        # LABEL: CeladonGymErikaText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_ERIKA

        # Jump to z, .beforeBeat
        # 	CheckEventReuseA EVENT_GOT_TM21

        # Jump to nz, .afterBeat
        # self.z, CeladonGymReceiveTM21()
        # self.DisableWaitingAfterTextDisplay()
        # Jump to .done
        # .afterBeat

        self.HL = .PostBattleAdviceText
        # self.PrintText()
        # Jump to .done
        # .beforeBeat

        self.HL = .PreBattleText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = .ReceivedRainbowBadgeText
        self.DE = .ReceivedRainbowBadgeText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0x4
        # 	ld [wGymLeaderNo], a

        self.A = SCRIPT_CELADONGYM_ERIKA_POST_BATTLE
        # 	ld [wCeladonGymCurScript], a

        # 	ld [wCurMapScript], a

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .PreBattleText
        # 	text_far _CeladonGymErikaPreBattleText

        # 	text_end

        # 

        # LABEL: .ReceivedRainbowBadgeText
        # 	text_far _CeladonGymErikaReceivedRainbowBadgeText

        # 	text_end

        # 

        # LABEL: .PostBattleAdviceText
        # 	text_far _CeladonGymErikaPostBattleAdviceText

        # 	text_end

        # 

        # LABEL: CeladonGymRainbowBadgeInfoText
        # 	text_far _CeladonGymRainbowBadgeInfoText

        # 	text_end

        # 

        # LABEL: CeladonGymReceivedTM21Text
        # 	text_far _CeladonGymReceivedTM21Text

        # 	sound_get_item_1

        # 	text_far _TM21ExplanationText

        # 	text_end

        # 

        # LABEL: CeladonGymTM21NoRoomText
        # 	text_far _CeladonGymTM21NoRoomText

        # 	text_end

        # 

        # LABEL: CeladonGymCooltrainerF1Text
        # 	text_asm

        self.HL = CeladonGymTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeladonGymBattleText2
        # 	text_far _CeladonGymBattleText2

        # 	text_end

        # 

        # LABEL: CeladonGymEndBattleText2
        # 	text_far _CeladonGymEndBattleText2

        # 	text_end

        # 

        # LABEL: CeladonGymAfterBattleText2
        # 	text_far _CeladonGymAfterBattleText2

        # 	text_end

        # 

        # LABEL: CeladonGymBeauty1Text
        # 	text_asm

        self.HL = CeladonGymTrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeladonGymBattleText3
        # 	text_far _CeladonGymBattleText3

        # 	text_end

        # 

        # LABEL: CeladonGymEndBattleText3
        # 	text_far _CeladonGymEndBattleText3

        # 	text_end

        # 

        # LABEL: CeladonGymAfterBattleText3
        # 	text_far _CeladonGymAfterBattleText3

        # 	text_end

        # 

        # LABEL: CeladonGymCooltrainerF2Text
        # 	text_asm

        self.HL = CeladonGymTrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeladonGymBattleText4
        # 	text_far _CeladonGymBattleText4

        # 	text_end

        # 

        # LABEL: CeladonGymEndBattleText4
        # 	text_far _CeladonGymEndBattleText4

        # 	text_end

        # 

        # LABEL: CeladonGymAfterBattleText4
        # 	text_far _CeladonGymAfterBattleText4

        # 	text_end

        # 

        # LABEL: CeladonGymBeauty2Text
        # 	text_asm

        self.HL = CeladonGymTrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeladonGymBattleText5
        # 	text_far _CeladonGymBattleText5

        # 	text_end

        # 

        # LABEL: CeladonGymEndBattleText5
        # 	text_far _CeladonGymEndBattleText5

        # 	text_end

        # 

        # LABEL: CeladonGymAfterBattleText5
        # 	text_far _CeladonGymAfterBattleText5

        # 	text_end

        # 

        # LABEL: CeladonGymCooltrainerF3Text
        # 	text_asm

        self.HL = CeladonGymTrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeladonGymBattleText6
        # 	text_far _CeladonGymBattleText6

        # 	text_end

        # 

        # LABEL: CeladonGymEndBattleText6
        # 	text_far _CeladonGymEndBattleText6

        # 	text_end

        # 

        # LABEL: CeladonGymAfterBattleText6
        # 	text_far _CeladonGymAfterBattleText6

        # 	text_end

        # 

        # LABEL: CeladonGymBeauty3Text
        # 	text_asm

        self.HL = CeladonGymTrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeladonGymBattleText7
        # 	text_far _CeladonGymBattleText7

        # 	text_end

        # 

        # LABEL: CeladonGymEndBattleText7
        # 	text_far _CeladonGymEndBattleText7

        # 	text_end

        # 

        # LABEL: CeladonGymAfterBattleText7
        # 	text_far _CeladonGymAfterBattleText7

        # 	text_end

        # 

        # LABEL: CeladonGymCooltrainerF4Text
        # 	text_asm

        self.HL = CeladonGymTrainerHeader6
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeladonGymBattleText8
        # 	text_far _CeladonGymBattleText8

        # 	text_end

        # 

        # LABEL: CeladonGymEndBattleText8
        # 	text_far _CeladonGymEndBattleText8

        # 	text_end

        # 

        # LABEL: CeladonGymAfterBattleText8
        # 	text_far _CeladonGymAfterBattleText8

        # 	text_end


