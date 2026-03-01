class Z80_scripts_ViridianGym:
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
        # LABEL: ViridianGym_Script
        self.HL = .CityName
        self.DE = .LeaderName
        # self.LoadGymLeaderAndCityName()
        # self.EnableAutoTextBoxDrawing()
        self.HL = ViridianGymTrainerHeaders
        self.DE = ViridianGym_ScriptPointers
        self.A = [wViridianGymCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wViridianGymCurScript], a

        return
        # 

        # LABEL: .CityName
        # 	db "VIRIDIAN CITY@"

        # 

        # LABEL: .LeaderName
        # 	db "GIOVANNI@"

        # 

        # LABEL: ViridianGymResetScripts
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wViridianGymCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: ViridianGym_ScriptPointers
        # 	def_script_pointers

        # 	dw_const ViridianGymDefaultScript,              SCRIPT_VIRIDIANGYM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_VIRIDIANGYM_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_VIRIDIANGYM_END_BATTLE

        # 	dw_const ViridianGymGiovanniPostBattle,         SCRIPT_VIRIDIANGYM_GIOVANNI_POST_BATTLE

        # 	dw_const ViridianGymPlayerSpinningScript,       SCRIPT_VIRIDIANGYM_PLAYER_SPINNING

        # 

        # LABEL: ViridianGymDefaultScript
        self.A = [wYCoord]
        self.B = self.A
        self.A = [wXCoord]
        self.C = self.A
        self.HL = ViridianGymArrowTilePlayerMovement
        # self.DecodeArrowMovementRLE()
        # Compare A with $ff
        # Jump to z, CheckFightingMapTrainers
        # self.StartSimulatingJoypadStates()
        self.HL = wMovementFlags
        # 	set BIT_SPINNING, [hl]

        self.A = SFX_ARROW_TILES
        # self.PlaySound()
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_VIRIDIANGYM_PLAYER_SPINNING
        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: ViridianGymArrowTilePlayerMovement
        # 	map_coord_movement 19, 11, ViridianGymArrowMovement1

        # 	map_coord_movement 19,  1, ViridianGymArrowMovement2

        # 	map_coord_movement 18,  2, ViridianGymArrowMovement3

        # 	map_coord_movement 11,  2, ViridianGymArrowMovement4

        # 	map_coord_movement 16, 10, ViridianGymArrowMovement5

        # 	map_coord_movement  4,  6, ViridianGymArrowMovement6

        # 	map_coord_movement  5, 13, ViridianGymArrowMovement7

        # 	map_coord_movement  4, 14, ViridianGymArrowMovement8

        # 	map_coord_movement  0, 15, ViridianGymArrowMovement9

        # 	map_coord_movement  1, 15, ViridianGymArrowMovement10

        # 	map_coord_movement 13, 16, ViridianGymArrowMovement11

        # 	map_coord_movement 13, 17, ViridianGymArrowMovement12

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement1
        # 	db PAD_UP, 9

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement2
        # 	db PAD_LEFT, 8

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement3
        # 	db PAD_DOWN, 9

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement4
        # 	db PAD_RIGHT, 6

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement5
        # 	db PAD_DOWN, 2

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement6
        # 	db PAD_DOWN, 7

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement7
        # 	db PAD_RIGHT, 8

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement8
        # 	db PAD_RIGHT, 9

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement9
        # 	db PAD_UP, 8

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement10
        # 	db PAD_UP, 6

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement11
        # 	db PAD_LEFT, 6

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymArrowMovement12
        # 	db PAD_LEFT, 12

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymPlayerSpinningScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # Jump to nz, .ViridianGymLoadSpinnerArrow
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.HL = wMovementFlags
        # 	res BIT_SPINNING, [hl]

        self.A = SCRIPT_VIRIDIANGYM_DEFAULT
        # 	ld [wCurMapScript], a

        return
        # .ViridianGymLoadSpinnerArrow

        # 	farjp LoadSpinnerArrowTiles

        # 

        # LABEL: ViridianGymGiovanniPostBattle
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, ViridianGymResetScripts
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # ; fallthrough

        # LABEL: ViridianGymReceiveTM27
        self.A = TEXT_VIRIDIANGYM_GIOVANNI_EARTH_BADGE_INFO
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_BEAT_VIRIDIAN_GYM_GIOVANNI

        # 	lb bc, TM_FISSURE, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.A = TEXT_VIRIDIANGYM_GIOVANNI_RECEIVED_TM27
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_GOT_TM27

        # Jump to .gym_victory
        # .bag_full

        self.A = TEXT_VIRIDIANGYM_GIOVANNI_TM27_NO_ROOM
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .gym_victory

        self.HL = wObtainedBadges
        # 	set BIT_EARTHBADGE, [hl]

        self.HL = wBeatGymFlags
        # 	set BIT_EARTHBADGE, [hl]

        # 

        # 	; deactivate gym trainers

        # 	SetEventRange EVENT_BEAT_VIRIDIAN_GYM_TRAINER_0, EVENT_BEAT_VIRIDIAN_GYM_TRAINER_7

        # 

        self.A = HS_ROUTE_22_RIVAL_2
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        # 	SetEvents EVENT_2ND_ROUTE22_RIVAL_BATTLE, EVENT_ROUTE22_RIVAL_WANTS_BATTLE

        # Jump to ViridianGymResetScripts
        # 

        # LABEL: ViridianGym_TextPointers
        # 	def_text_pointers

        # 	dw_const ViridianGymGiovanniText,               TEXT_VIRIDIANGYM_GIOVANNI

        # 	dw_const ViridianGymCooltrainerM1Text,          TEXT_VIRIDIANGYM_COOLTRAINER_M1

        # 	dw_const ViridianGymHiker1Text,                 TEXT_VIRIDIANGYM_HIKER1

        # 	dw_const ViridianGymRocker1Text,                TEXT_VIRIDIANGYM_ROCKER1

        # 	dw_const ViridianGymHiker2Text,                 TEXT_VIRIDIANGYM_HIKER2

        # 	dw_const ViridianGymCooltrainerM2Text,          TEXT_VIRIDIANGYM_COOLTRAINER_M2

        # 	dw_const ViridianGymHiker3Text,                 TEXT_VIRIDIANGYM_HIKER3

        # 	dw_const ViridianGymRocker2Text,                TEXT_VIRIDIANGYM_ROCKER2

        # 	dw_const ViridianGymCooltrainerM3Text,          TEXT_VIRIDIANGYM_COOLTRAINER_M3

        # 	dw_const ViridianGymGymGuideText,               TEXT_VIRIDIANGYM_GYM_GUIDE

        # 	dw_const PickUpItemText,                        TEXT_VIRIDIANGYM_REVIVE

        # 	dw_const ViridianGymGiovanniEarthBadgeInfoText, TEXT_VIRIDIANGYM_GIOVANNI_EARTH_BADGE_INFO

        # 	dw_const ViridianGymGiovanniReceivedTM27Text,   TEXT_VIRIDIANGYM_GIOVANNI_RECEIVED_TM27

        # 	dw_const ViridianGymGiovanniTM27NoRoomText,     TEXT_VIRIDIANGYM_GIOVANNI_TM27_NO_ROOM

        # 

        # LABEL: ViridianGymTrainerHeaders
        # 	def_trainers 2

        # LABEL: ViridianGymTrainerHeader0
        # 	trainer EVENT_BEAT_VIRIDIAN_GYM_TRAINER_0, 4, ViridianGymCooltrainerM1BattleText, ViridianGymCooltrainerM1EndBattleText, ViridianGymCooltrainerM1AfterBattleText

        # LABEL: ViridianGymTrainerHeader1
        # 	trainer EVENT_BEAT_VIRIDIAN_GYM_TRAINER_1, 4, ViridianGymHiker1BattleText, ViridianGymHiker1EndBattleText, ViridianGymHiker1AfterBattleText

        # LABEL: ViridianGymTrainerHeader2
        # 	trainer EVENT_BEAT_VIRIDIAN_GYM_TRAINER_2, 4, ViridianGymRocker1BattleText, ViridianGymRocker1EndBattleText, ViridianGymRocker1AfterBattleText

        # LABEL: ViridianGymTrainerHeader3
        # 	trainer EVENT_BEAT_VIRIDIAN_GYM_TRAINER_3, 2, ViridianGymHiker2BattleText, ViridianGymHiker2EndBattleText, ViridianGymHiker2AfterBattleText

        # LABEL: ViridianGymTrainerHeader4
        # 	trainer EVENT_BEAT_VIRIDIAN_GYM_TRAINER_4, 3, ViridianGymCooltrainerM2BattleText, ViridianGymCooltrainerM2EndBattleText, ViridianGymCooltrainerM2AfterBattleText

        # LABEL: ViridianGymTrainerHeader5
        # 	trainer EVENT_BEAT_VIRIDIAN_GYM_TRAINER_5, 4, ViridianGymHiker3BattleText, ViridianGymHiker3EndBattleText, ViridianGymHiker3AfterBattleText

        # LABEL: ViridianGymTrainerHeader6
        # 	trainer EVENT_BEAT_VIRIDIAN_GYM_TRAINER_6, 3, ViridianGymRocker2BattleText, ViridianGymRocker2EndBattleText, ViridianGymRocker2AfterBattleText

        # LABEL: ViridianGymTrainerHeader7
        # 	trainer EVENT_BEAT_VIRIDIAN_GYM_TRAINER_7, 4, ViridianGymCooltrainerM3BattleText, ViridianGymCooltrainerM3EndBattleText, ViridianGymCooltrainerM3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: ViridianGymGiovanniText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_VIRIDIAN_GYM_GIOVANNI

        # Jump to z, .beforeBeat
        # 	CheckEventReuseA EVENT_GOT_TM27

        # Jump to nz, .afterBeat
        # self.z, ViridianGymReceiveTM27()
        # self.DisableWaitingAfterTextDisplay()
        # Jump to .text_script_end
        # .afterBeat

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = .PostBattleAdviceText
        # self.PrintText()
        # self.GBFadeOutToBlack()
        self.A = HS_VIRIDIAN_GYM_GIOVANNI
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # self.UpdateSprites()
        # self.Delay3()
        # self.GBFadeInFromBlack()
        # Jump to .text_script_end
        # .beforeBeat

        self.HL = .PreBattleText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = .ReceivedEarthBadgeText
        self.DE = .ReceivedEarthBadgeText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0x8
        # 	ld [wGymLeaderNo], a

        self.A = SCRIPT_VIRIDIANGYM_GIOVANNI_POST_BATTLE
        # 	ld [wViridianGymCurScript], a

        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .PreBattleText
        # 	text_far _ViridianGymGiovanniPreBattleText

        # 	text_end

        # 

        # LABEL: .ReceivedEarthBadgeText
        # 	text_far _ViridianGymGiovanniReceivedEarthBadgeText

        # 	sound_level_up ; probably supposed to play SFX_GET_ITEM_1 but the wrong music bank is loaded

        # 	text_end

        # 

        # LABEL: .PostBattleAdviceText
        # 	text_far _ViridianGymGiovanniPostBattleAdviceText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: ViridianGymGiovanniEarthBadgeInfoText
        # 	text_far _ViridianGymGiovanniEarthBadgeInfoText

        # 	text_end

        # 

        # LABEL: ViridianGymGiovanniReceivedTM27Text
        # 	text_far _ViridianGymGiovanniReceivedTM27Text

        # 	sound_get_item_1

        # 

        # LABEL: ViridianGymGiovanniTM27ExplanationText
        # 	text_far _ViridianGymGiovanniTM27ExplanationText

        # 	text_end

        # 

        # LABEL: ViridianGymGiovanniTM27NoRoomText
        # 	text_far _ViridianGymGiovanniTM27NoRoomText

        # 	text_end

        # 

        # LABEL: ViridianGymCooltrainerM1Text
        # 	text_asm

        self.HL = ViridianGymTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianGymCooltrainerM1BattleText
        # 	text_far _ViridianGymCooltrainerM1BattleText

        # 	text_end

        # 

        # LABEL: ViridianGymCooltrainerM1EndBattleText
        # 	text_far _ViridianGymCooltrainerM1EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymCooltrainerM1AfterBattleText
        # 	text_far _ViridianGymCooltrainerM1AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymHiker1Text
        # 	text_asm

        self.HL = ViridianGymTrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianGymHiker1BattleText
        # 	text_far _ViridianGymHiker1BattleText

        # 	text_end

        # 

        # LABEL: ViridianGymHiker1EndBattleText
        # 	text_far _ViridianGymHiker1EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymHiker1AfterBattleText
        # 	text_far _ViridianGymHiker1AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymRocker1Text
        # 	text_asm

        self.HL = ViridianGymTrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianGymRocker1BattleText
        # 	text_far _ViridianGymRocker1BattleText

        # 	text_end

        # 

        # LABEL: ViridianGymRocker1EndBattleText
        # 	text_far _ViridianGymRocker1EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymRocker1AfterBattleText
        # 	text_far _ViridianGymRocker1AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymHiker2Text
        # 	text_asm

        self.HL = ViridianGymTrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianGymHiker2BattleText
        # 	text_far _ViridianGymHiker2BattleText

        # 	text_end

        # 

        # LABEL: ViridianGymHiker2EndBattleText
        # 	text_far _ViridianGymHiker2EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymHiker2AfterBattleText
        # 	text_far _ViridianGymHiker2AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymCooltrainerM2Text
        # 	text_asm

        self.HL = ViridianGymTrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianGymCooltrainerM2BattleText
        # 	text_far _ViridianGymCooltrainerM2BattleText

        # 	text_end

        # 

        # LABEL: ViridianGymCooltrainerM2EndBattleText
        # 	text_far _ViridianGymCooltrainerM2EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymCooltrainerM2AfterBattleText
        # 	text_far _ViridianGymCooltrainerM2AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymHiker3Text
        # 	text_asm

        self.HL = ViridianGymTrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianGymHiker3BattleText
        # 	text_far _ViridianGymHiker3BattleText

        # 	text_end

        # 

        # LABEL: ViridianGymHiker3EndBattleText
        # 	text_far _ViridianGymHiker3EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymHiker3AfterBattleText
        # 	text_far _ViridianGymHiker3AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymRocker2Text
        # 	text_asm

        self.HL = ViridianGymTrainerHeader6
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianGymRocker2BattleText
        # 	text_far _ViridianGymRocker2BattleText

        # 	text_end

        # 

        # LABEL: ViridianGymRocker2EndBattleText
        # 	text_far _ViridianGymRocker2EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymRocker2AfterBattleText
        # 	text_far _ViridianGymRocker2AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymCooltrainerM3Text
        # 	text_asm

        self.HL = ViridianGymTrainerHeader7
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianGymCooltrainerM3BattleText
        # 	text_far _ViridianGymCooltrainerM3BattleText

        # 	text_end

        # 

        # LABEL: ViridianGymCooltrainerM3EndBattleText
        # 	text_far _ViridianGymCooltrainerM3EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymCooltrainerM3AfterBattleText
        # 	text_far _ViridianGymCooltrainerM3AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymGymGuideText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_VIRIDIAN_GYM_GIOVANNI

        # Jump to nz, .afterBeat
        self.HL = ViridianGymGuidePreBattleText
        # self.PrintText()
        # Jump to .done
        # .afterBeat

        self.HL = ViridianGymGuidePostBattleText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianGymGuidePreBattleText
        # 	text_far _ViridianGymGuidePreBattleText

        # 	text_end

        # 

        # LABEL: ViridianGymGuidePostBattleText
        # 	text_far _ViridianGymGuidePostBattleText

        # 	text_end


