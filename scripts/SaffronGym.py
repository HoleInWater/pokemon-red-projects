class Z80_scripts_SaffronGym:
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
        # LABEL: SaffronGym_Script
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # self.nz, .LoadNames()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SaffronGymTrainerHeaders
        self.DE = SaffronGym_ScriptPointers
        self.A = [wSaffronGymCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSaffronGymCurScript], a

        return
        # 

        # LABEL: .LoadNames
        self.HL = .CityName
        self.DE = .LeaderName
        # Jump to LoadGymLeaderAndCityName
        # 

        # LABEL: .CityName
        # 	db "SAFFRON CITY@"

        # 

        # LABEL: .LeaderName
        # 	db "SABRINA@"

        # 

        # LABEL: SaffronGymResetScripts
        self.A = 0  #  SCRIPT_SAFFRONGYM_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wSaffronGymCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: SaffronGym_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SAFFRONGYM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SAFFRONGYM_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SAFFRONGYM_END_BATTLE

        # 	dw_const SaffronGymSabrinaPostBattle,           SCRIPT_SAFFRONGYM_SABRINA_POST_BATTLE

        # 

        # LABEL: SaffronGymSabrinaPostBattle
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, SaffronGymResetScripts
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 

        # LABEL: SaffronGymSabrinaReceiveTM46Script
        self.A = TEXT_SAFFRONGYM_SABRINA_MARSH_BADGE_INFO
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_BEAT_SABRINA

        # 	lb bc, TM_PSYWAVE, 1

        # self.GiveItem()
        # Jump to nc, .BagFull
        self.A = TEXT_SAFFRONGYM_SABRINA_RECEIVED_TM46
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_GOT_TM46

        # Jump to .gymVictory
        # .BagFull

        self.A = TEXT_SAFFRONGYM_SABRINA_TM46_NO_ROOM
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .gymVictory

        self.HL = wObtainedBadges
        # 	set BIT_MARSHBADGE, [hl]

        self.HL = wBeatGymFlags
        # 	set BIT_MARSHBADGE, [hl]

        # 

        # 	; deactivate gym trainers

        # 	SetEventRange EVENT_BEAT_SAFFRON_GYM_TRAINER_0, EVENT_BEAT_SAFFRON_GYM_TRAINER_6

        # 

        # Jump to SaffronGymResetScripts
        # 

        # LABEL: SaffronGym_TextPointers
        # 	def_text_pointers

        # 	dw_const SaffronGymSabrinaText,               TEXT_SAFFRONGYM_SABRINA

        # 	dw_const SaffronGymChanneler1Text,            TEXT_SAFFRONGYM_CHANNELER1

        # 	dw_const SaffronGymYoungster1Text,            TEXT_SAFFRONGYM_YOUNGSTER1

        # 	dw_const SaffronGymChanneler2Text,            TEXT_SAFFRONGYM_CHANNELER2

        # 	dw_const SaffronGymYoungster2Text,            TEXT_SAFFRONGYM_YOUNGSTER2

        # 	dw_const SaffronGymChanneler3Text,            TEXT_SAFFRONGYM_CHANNELER3

        # 	dw_const SaffronGymYoungster3Text,            TEXT_SAFFRONGYM_YOUNGSTER3

        # 	dw_const SaffronGymYoungster4Text,            TEXT_SAFFRONGYM_YOUNGSTER4

        # 	dw_const SaffronGymGymGuideText,              TEXT_SAFFRONGYM_GYM_GUIDE

        # 	dw_const SaffronGymSabrinaMarshBadgeInfoText, TEXT_SAFFRONGYM_SABRINA_MARSH_BADGE_INFO

        # 	dw_const SaffronGymSabrinaReceivedTM46Text,   TEXT_SAFFRONGYM_SABRINA_RECEIVED_TM46

        # 	dw_const SaffronGymSabrinaTM46NoRoomText,     TEXT_SAFFRONGYM_SABRINA_TM46_NO_ROOM

        # 

        # LABEL: SaffronGymTrainerHeaders
        # 	def_trainers 2

        # LABEL: SaffronGymTrainerHeader0
        # 	trainer EVENT_BEAT_SAFFRON_GYM_TRAINER_0, 3, SaffronGymChanneler1BattleText, SaffronGymChanneler1EndBattleText, SaffronGymChanneler1AfterBattleText

        # LABEL: SaffronGymTrainerHeader1
        # 	trainer EVENT_BEAT_SAFFRON_GYM_TRAINER_1, 3, SaffronGymYoungster1BattleText, SaffronGymYoungster1EndBattleText, SaffronGymYoungster1AfterBattleText

        # LABEL: SaffronGymTrainerHeader2
        # 	trainer EVENT_BEAT_SAFFRON_GYM_TRAINER_2, 3, SaffronGymChanneler2BattleText, SaffronGymChanneler2EndBattleText, SaffronGymChanneler2AfterBattleText

        # LABEL: SaffronGymTrainerHeader3
        # 	trainer EVENT_BEAT_SAFFRON_GYM_TRAINER_3, 3, SaffronGymYoungster2BattleText, SaffronGymYoungster2EndBattleText, SaffronGymYoungster2AfterBattleText

        # LABEL: SaffronGymTrainerHeader4
        # 	trainer EVENT_BEAT_SAFFRON_GYM_TRAINER_4, 3, SaffronGymChanneler3BattleText, SaffronGymChanneler3EndBattleText, SaffronGymChanneler3AfterBattleText

        # LABEL: SaffronGymTrainerHeader5
        # 	trainer EVENT_BEAT_SAFFRON_GYM_TRAINER_5, 3, SaffronGymYoungster3BattleText, SaffronGymYoungster3EndBattleText, SaffronGymYoungster3AfterBattleText

        # LABEL: SaffronGymTrainerHeader6
        # 	trainer EVENT_BEAT_SAFFRON_GYM_TRAINER_6, 3, SaffronGymYoungster4BattleText, SaffronGymYoungster4EndBattleText, SaffronGymYoungster4AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SaffronGymSabrinaText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_SABRINA

        # Jump to z, .beforeBeat
        # 	CheckEventReuseA EVENT_GOT_TM46

        # Jump to nz, .afterBeat
        # self.z, SaffronGymSabrinaReceiveTM46Script()
        # self.DisableWaitingAfterTextDisplay()
        # Jump to .done
        # .afterBeat

        self.HL = .PostBattleAdviceText
        # self.PrintText()
        # Jump to .done
        # .beforeBeat

        self.HL = .Text
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = .ReceivedMarshBadgeText
        self.DE = .ReceivedMarshBadgeText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0x6
        # 	ld [wGymLeaderNo], a

        self.A = SCRIPT_SAFFRONGYM_SABRINA_POST_BATTLE
        # 	ld [wSaffronGymCurScript], a

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SaffronGymSabrinaText

        # 	text_end

        # 

        # LABEL: .ReceivedMarshBadgeText
        # 	text_far _SaffronGymSabrinaReceivedMarshBadgeText

        # 	sound_get_key_item ; actually plays the second channel of SFX_BALL_POOF due to the wrong music bank being loaded

        # 	text_promptbutton

        # 	text_end

        # 

        # LABEL: .PostBattleAdviceText
        # 	text_far _SaffronGymSabrinaPostBattleAdviceText

        # 	text_end

        # 

        # LABEL: SaffronGymSabrinaMarshBadgeInfoText
        # 	text_far _SaffronGymSabrinaMarshBadgeInfoText

        # 	text_end

        # 

        # LABEL: SaffronGymSabrinaReceivedTM46Text
        # 	text_far _SaffronGymSabrinaReceivedTM46Text

        # 	sound_get_item_1

        # 	text_far _TM46ExplanationText

        # 	text_end

        # 

        # LABEL: SaffronGymSabrinaTM46NoRoomText
        # 	text_far _SaffronGymSabrinaTM46NoRoomText

        # 	text_end

        # 

        # LABEL: SaffronGymChanneler1Text
        # 	text_asm

        self.HL = SaffronGymTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SaffronGymYoungster1Text
        # 	text_asm

        self.HL = SaffronGymTrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SaffronGymChanneler2Text
        # 	text_asm

        self.HL = SaffronGymTrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SaffronGymYoungster2Text
        # 	text_asm

        self.HL = SaffronGymTrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SaffronGymChanneler3Text
        # 	text_asm

        self.HL = SaffronGymTrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SaffronGymYoungster3Text
        # 	text_asm

        self.HL = SaffronGymTrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SaffronGymYoungster4Text
        # 	text_asm

        self.HL = SaffronGymTrainerHeader6
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SaffronGymGymGuideText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_SABRINA

        # Jump to nz, .afterBeat
        self.HL = .ChampInMakingText
        # self.PrintText()
        # Jump to .done
        # .afterBeat

        self.HL = .BeatSabrinaText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .ChampInMakingText
        # 	text_far _SaffronGymGuideChampInMakingText

        # 	text_end

        # 

        # LABEL: .BeatSabrinaText
        # 	text_far _SaffronGymGuideBeatSabrinaText

        # 	text_end

        # 

        # LABEL: SaffronGymChanneler1BattleText
        # 	text_far _SaffronGymChanneler1BattleText

        # 	text_end

        # 

        # LABEL: SaffronGymChanneler1EndBattleText
        # 	text_far _SaffronGymChanneler1EndBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymChanneler1AfterBattleText
        # 	text_far _SaffronGymChanneler1AfterBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster1BattleText
        # 	text_far _SaffronGymYoungster1BattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster1EndBattleText
        # 	text_far _SaffronGymYoungster1EndBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster1AfterBattleText
        # 	text_far _SaffronGymYoungster1AfterBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymChanneler2BattleText
        # 	text_far _SaffronGymChanneler2BattleText

        # 	text_end

        # 

        # LABEL: SaffronGymChanneler2EndBattleText
        # 	text_far _SaffronGymChanneler2EndBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymChanneler2AfterBattleText
        # 	text_far _SaffronGymChanneler2AfterBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster2BattleText
        # 	text_far _SaffronGymYoungster2BattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster2EndBattleText
        # 	text_far _SaffronGymYoungster2EndBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster2AfterBattleText
        # 	text_far _SaffronGymYoungster2AfterBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymChanneler3BattleText
        # 	text_far _SaffronGymChanneler3BattleText

        # 	text_end

        # 

        # LABEL: SaffronGymChanneler3EndBattleText
        # 	text_far _SaffronGymChanneler3EndBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymChanneler3AfterBattleText
        # 	text_far _SaffronGymChanneler3AfterBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster3BattleText
        # 	text_far _SaffronGymYoungster3BattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster3EndBattleText
        # 	text_far _SaffronGymYoungster3EndBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster3AfterBattleText
        # 	text_far _SaffronGymYoungster3AfterBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster4BattleText
        # 	text_far _SaffronGymYoungster4BattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster4EndBattleText
        # 	text_far _SaffronGymYoungster4EndBattleText

        # 	text_end

        # 

        # LABEL: SaffronGymYoungster4AfterBattleText
        # 	text_far _SaffronGymYoungster4AfterBattleText

        # 	text_end


