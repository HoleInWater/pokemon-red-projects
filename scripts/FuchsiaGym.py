class Z80_scripts_FuchsiaGym:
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
        # LABEL: FuchsiaGym_Script
        # self..LoadNames()
        # self.EnableAutoTextBoxDrawing()
        self.HL = FuchsiaGymTrainerHeaders
        self.DE = FuchsiaGym_ScriptPointers
        self.A = [wFuchsiaGymCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wFuchsiaGymCurScript], a

        return
        # 

        # LABEL: .LoadNames
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # 	ret z

        self.HL = .CityName
        self.DE = .LeaderName
        # self.LoadGymLeaderAndCityName()
        return
        # 

        # LABEL: .CityName
        # 	db "FUCHSIA CITY@"

        # 

        # LABEL: .LeaderName
        # 	db "KOGA@"

        # 

        # LABEL: FuchsiaGymResetScripts
        self.A = 0  #  SCRIPT_FUCHSIAGYM_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wFuchsiaGymCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: FuchsiaGym_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_FUCHSIAGYM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_FUCHSIAGYM_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_FUCHSIAGYM_END_BATTLE

        # 	dw_const FuchsiaGymKogaPostBattleScript,        SCRIPT_FUCHSIAGYM_KOGA_POST_BATTLE

        # 

        # LABEL: FuchsiaGymKogaPostBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, FuchsiaGymResetScripts
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # ; fallthrough

        # LABEL: FuchsiaGymReceiveTM06
        self.A = TEXT_FUCHSIAGYM_KOGA_SOUL_BADGE_INFO
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_BEAT_KOGA

        # 	lb bc, TM_TOXIC, 1

        # self.GiveItem()
        # Jump to nc, .BagFull
        self.A = TEXT_FUCHSIAGYM_KOGA_RECEIVED_TM06
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_GOT_TM06

        # Jump to .gymVictory
        # .BagFull

        self.A = TEXT_FUCHSIAGYM_KOGA_TM06_NO_ROOM
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .gymVictory

        self.HL = wObtainedBadges
        # 	set BIT_SOULBADGE, [hl]

        self.HL = wBeatGymFlags
        # 	set BIT_SOULBADGE, [hl]

        # 

        # 	; deactivate gym trainers

        # 	SetEventRange EVENT_BEAT_FUCHSIA_GYM_TRAINER_0, EVENT_BEAT_FUCHSIA_GYM_TRAINER_5

        # 

        # Jump to FuchsiaGymResetScripts
        # 

        # LABEL: FuchsiaGym_TextPointers
        # 	def_text_pointers

        # 	dw_const FuchsiaGymKogaText,              TEXT_FUCHSIAGYM_KOGA

        # 	dw_const FuchsiaGymRocker1Text,           TEXT_FUCHSIAGYM_ROCKER1

        # 	dw_const FuchsiaGymRocker2Text,           TEXT_FUCHSIAGYM_ROCKER2

        # 	dw_const FuchsiaGymRocker3Text,           TEXT_FUCHSIAGYM_ROCKER3

        # 	dw_const FuchsiaGymRocker4Text,           TEXT_FUCHSIAGYM_ROCKER4

        # 	dw_const FuchsiaGymRocker5Text,           TEXT_FUCHSIAGYM_ROCKER5

        # 	dw_const FuchsiaGymRocker6Text,           TEXT_FUCHSIAGYM_ROCKER6

        # 	dw_const FuchsiaGymGymGuideText,          TEXT_FUCHSIAGYM_GYM_GUIDE

        # 	dw_const FuchsiaGymKogaSoulBadgeInfoText, TEXT_FUCHSIAGYM_KOGA_SOUL_BADGE_INFO

        # 	dw_const FuchsiaGymKogaReceivedTM06Text,  TEXT_FUCHSIAGYM_KOGA_RECEIVED_TM06

        # 	dw_const FuchsiaGymKogaTM06NoRoomText,    TEXT_FUCHSIAGYM_KOGA_TM06_NO_ROOM

        # 

        # LABEL: FuchsiaGymTrainerHeaders
        # 	def_trainers 2

        # LABEL: FuchsiaGymTrainerHeader0
        # 	trainer EVENT_BEAT_FUCHSIA_GYM_TRAINER_0, 2, FuchsiaGymRocker1BattleText, FuchsiaGymRocker1EndBattleText, FuchsiaGymRocker1AfterBattleText

        # LABEL: FuchsiaGymTrainerHeader1
        # 	trainer EVENT_BEAT_FUCHSIA_GYM_TRAINER_1, 2, FuchsiaGymRocker2BattleText, FuchsiaGymRocker2EndBattleText, FuchsiaGymRocker2AfterBattleText

        # LABEL: FuchsiaGymTrainerHeader2
        # 	trainer EVENT_BEAT_FUCHSIA_GYM_TRAINER_2, 4, FuchsiaGymRocker3BattleText, FuchsiaGymRocker3EndBattleText, FuchsiaGymRocker3AfterBattleText

        # LABEL: FuchsiaGymTrainerHeader3
        # 	trainer EVENT_BEAT_FUCHSIA_GYM_TRAINER_3, 2, FuchsiaGymRocker4BattleText, FuchsiaGymRocker4EndBattleText, FuchsiaGymRocker4AfterBattleText

        # LABEL: FuchsiaGymTrainerHeader4
        # 	trainer EVENT_BEAT_FUCHSIA_GYM_TRAINER_4, 2, FuchsiaGymRocker5BattleText, FuchsiaGymRocker5EndBattleText, FuchsiaGymRocker5AfterBattleText

        # LABEL: FuchsiaGymTrainerHeader5
        # 	trainer EVENT_BEAT_FUCHSIA_GYM_TRAINER_5, 2, FuchsiaGymRocker6BattleText, FuchsiaGymRocker6EndBattleText, FuchsiaGymRocker6AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: FuchsiaGymKogaText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_KOGA

        # Jump to z, .beforeBeat
        # 	CheckEventReuseA EVENT_GOT_TM06

        # Jump to nz, .afterBeat
        # self.z, FuchsiaGymReceiveTM06()
        # self.DisableWaitingAfterTextDisplay()
        # Jump to .done
        # .afterBeat

        self.HL = .PostBattleAdviceText
        # self.PrintText()
        # Jump to .done
        # .beforeBeat

        self.HL = .BeforeBattleText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = .ReceivedSoulBadgeText
        self.DE = .ReceivedSoulBadgeText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0x5
        # 	ld [wGymLeaderNo], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = SCRIPT_FUCHSIAGYM_KOGA_POST_BATTLE
        # 	ld [wFuchsiaGymCurScript], a

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .BeforeBattleText
        # 	text_far _FuchsiaGymKogaBeforeBattleText

        # 	text_end

        # 

        # LABEL: .ReceivedSoulBadgeText
        # 	text_far _FuchsiaGymKogaReceivedSoulBadgeText

        # 	text_end

        # 

        # LABEL: .PostBattleAdviceText
        # 	text_far _FuchsiaGymKogaPostBattleAdviceText

        # 	text_end

        # 

        # LABEL: FuchsiaGymKogaSoulBadgeInfoText
        # 	text_far _FuchsiaGymKogaSoulBadgeInfoText

        # 	text_end

        # 

        # LABEL: FuchsiaGymKogaReceivedTM06Text
        # 	text_far _FuchsiaGymKogaReceivedTM06Text

        # 	sound_get_key_item

        # 	text_far _FuchsiaGymKogaTM06ExplanationText

        # 	text_end

        # 

        # LABEL: FuchsiaGymKogaTM06NoRoomText
        # 	text_far _FuchsiaGymKogaTM06NoRoomText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker1Text
        # 	text_asm

        self.HL = FuchsiaGymTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: FuchsiaGymRocker1BattleText
        # 	text_far _FuchsiaGymRocker1BattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker1EndBattleText
        # 	text_far _FuchsiaGymRocker1EndBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker1AfterBattleText
        # 	text_far _FuchsiaGymRocker1AfterBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker2Text
        # 	text_asm

        self.HL = FuchsiaGymTrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: FuchsiaGymRocker2BattleText
        # 	text_far _FuchsiaGymRocker2BattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker2EndBattleText
        # 	text_far _FuchsiaGymRocker2EndBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker2AfterBattleText
        # 	text_far _FuchsiaGymRocker2AfterBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker3Text
        # 	text_asm

        self.HL = FuchsiaGymTrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: FuchsiaGymRocker3BattleText
        # 	text_far _FuchsiaGymRocker3BattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker3EndBattleText
        # 	text_far _FuchsiaGymRocker3EndBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker3AfterBattleText
        # 	text_far _FuchsiaGymRocker3AfterBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker4Text
        # 	text_asm

        self.HL = FuchsiaGymTrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: FuchsiaGymRocker4BattleText
        # 	text_far _FuchsiaGymRocker4BattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker4EndBattleText
        # 	text_far _FuchsiaGymRocker4EndBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker4AfterBattleText
        # 	text_far _FuchsiaGymRocker4AfterBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker5Text
        # 	text_asm

        self.HL = FuchsiaGymTrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: FuchsiaGymRocker5BattleText
        # 	text_far _FuchsiaGymRocker5BattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker5EndBattleText
        # 	text_far _FuchsiaGymRocker5EndBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker5AfterBattleText
        # 	text_far _FuchsiaGymRocker5AfterBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker6Text
        # 	text_asm

        self.HL = FuchsiaGymTrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: FuchsiaGymRocker6BattleText
        # 	text_far _FuchsiaGymRocker6BattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker6EndBattleText
        # 	text_far _FuchsiaGymRocker6EndBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymRocker6AfterBattleText
        # 	text_far _FuchsiaGymRocker6AfterBattleText

        # 	text_end

        # 

        # LABEL: FuchsiaGymGymGuideText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_KOGA

        self.HL = .BeatKogaText
        # Jump to nz, .afterBeat
        self.HL = .ChampInMakingText
        # .afterBeat

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .ChampInMakingText
        # 	text_far _FuchsiaGymGymGuideChampInMakingText

        # 	text_end

        # 

        # LABEL: .BeatKogaText
        # 	text_far _FuchsiaGymGymGuideBeatKogaText

        # 	text_end


