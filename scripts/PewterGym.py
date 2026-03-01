class Z80_scripts_PewterGym:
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
        # LABEL: PewterGym_Script
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # self.nz, .LoadNames()
        # self.EnableAutoTextBoxDrawing()
        self.HL = PewterGymTrainerHeaders
        self.DE = PewterGym_ScriptPointers
        self.A = [wPewterGymCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPewterGymCurScript], a

        return
        # 

        # LABEL: .LoadNames
        self.HL = .CityName
        self.DE = .LeaderName
        # Jump to LoadGymLeaderAndCityName
        # 

        # LABEL: .CityName
        # 	db "PEWTER CITY@"

        # 

        # LABEL: .LeaderName
        # 	db "BROCK@"

        # 

        # LABEL: PewterGymResetScripts
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wPewterGymCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: PewterGym_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_PEWTERGYM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_PEWTERGYM_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_PEWTERGYM_END_BATTLE

        # 	dw_const PewterGymBrockPostBattle,              SCRIPT_PEWTERGYM_BROCK_POST_BATTLE

        # 

        # LABEL: PewterGymBrockPostBattle
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, PewterGymResetScripts
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # ; fallthrough

        # LABEL: PewterGymScriptReceiveTM34
        self.A = TEXT_PEWTERGYM_BROCK_WAIT_TAKE_THIS
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_BEAT_BROCK

        # 	lb bc, TM_BIDE, 1

        # self.GiveItem()
        # Jump to nc, .BagFull
        self.A = TEXT_PEWTERGYM_RECEIVED_TM34
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	SetEvent EVENT_GOT_TM34

        # Jump to .gymVictory
        # .BagFull

        self.A = TEXT_PEWTERGYM_TM34_NO_ROOM
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .gymVictory

        self.HL = wObtainedBadges
        # 	set BIT_BOULDERBADGE, [hl]

        self.HL = wBeatGymFlags
        # 	set BIT_BOULDERBADGE, [hl]

        # 

        self.A = HS_GYM_GUY
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_ROUTE_22_RIVAL_1
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # 

        # 	ResetEvents EVENT_1ST_ROUTE22_RIVAL_BATTLE, EVENT_ROUTE22_RIVAL_WANTS_BATTLE

        # 

        # 	; deactivate gym trainers

        # 	SetEvent EVENT_BEAT_PEWTER_GYM_TRAINER_0

        # 

        # Jump to PewterGymResetScripts
        # 

        # LABEL: PewterGym_TextPointers
        # 	def_text_pointers

        # 	dw_const PewterGymBrockText,             TEXT_PEWTERGYM_BROCK

        # 	dw_const PewterGymCooltrainerMText,      TEXT_PEWTERGYM_COOLTRAINER_M

        # 	dw_const PewterGymGuideText,             TEXT_PEWTERGYM_GYM_GUIDE

        # 	dw_const PewterGymBrockWaitTakeThisText, TEXT_PEWTERGYM_BROCK_WAIT_TAKE_THIS

        # 	dw_const PewterGymReceivedTM34Text,      TEXT_PEWTERGYM_RECEIVED_TM34

        # 	dw_const PewterGymTM34NoRoomText,        TEXT_PEWTERGYM_TM34_NO_ROOM

        # 

        # LABEL: PewterGymTrainerHeaders
        # 	def_trainers 2

        # LABEL: PewterGymTrainerHeader0
        # 	trainer EVENT_BEAT_PEWTER_GYM_TRAINER_0, 5, PewterGymCooltrainerMBattleText, PewterGymCooltrainerMEndBattleText, PewterGymCooltrainerMAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: PewterGymBrockText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_BROCK

        # Jump to z, .beforeBeat
        # 	CheckEventReuseA EVENT_GOT_TM34

        # Jump to nz, .afterBeat
        # self.z, PewterGymScriptReceiveTM34()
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

        self.HL = PewterGymBrockReceivedBoulderBadgeText
        self.DE = PewterGymBrockReceivedBoulderBadgeText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0x1
        # 	ld [wGymLeaderNo], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = SCRIPT_PEWTERGYM_BROCK_POST_BATTLE
        # 	ld [wPewterGymCurScript], a

        # 	ld [wCurMapScript], a

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .PreBattleText
        # 	text_far _PewterGymBrockPreBattleText

        # 	text_end

        # 

        # LABEL: .PostBattleAdviceText
        # 	text_far _PewterGymBrockPostBattleAdviceText

        # 	text_end

        # 

        # LABEL: PewterGymBrockWaitTakeThisText
        # 	text_far _PewterGymBrockWaitTakeThisText

        # 	text_end

        # 

        # LABEL: PewterGymReceivedTM34Text
        # 	text_far _PewterGymReceivedTM34Text

        # 	sound_get_item_1

        # 	text_far _TM34ExplanationText

        # 	text_end

        # 

        # LABEL: PewterGymTM34NoRoomText
        # 	text_far _PewterGymTM34NoRoomText

        # 	text_end

        # 

        # LABEL: PewterGymBrockReceivedBoulderBadgeText
        # 	text_far _PewterGymBrockReceivedBoulderBadgeText

        # 	sound_level_up ; probably supposed to play SFX_GET_ITEM_1 but the wrong music bank is loaded

        # 	text_far _PewterGymBrockBoulderBadgeInfoText ; Text to tell that the flash technique can be used

        # 	text_end

        # 

        # LABEL: PewterGymCooltrainerMText
        # 	text_asm

        self.HL = PewterGymTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PewterGymCooltrainerMBattleText
        # 	text_far _PewterGymCooltrainerMBattleText

        # 	text_end

        # 

        # LABEL: PewterGymCooltrainerMEndBattleText
        # 	text_far _PewterGymCooltrainerMEndBattleText

        # 	text_end

        # 

        # LABEL: PewterGymCooltrainerMAfterBattleText
        # 	text_far _PewterGymCooltrainerMAfterBattleText

        # 	text_end

        # 

        # LABEL: PewterGymGuideText
        # 	text_asm

        self.A = [wBeatGymFlags]
        # 	bit BIT_BOULDERBADGE, a

        # Jump to nz, .afterBeat
        self.HL = PewterGymGuidePreAdviceText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .PewterGymGuideBeginAdviceText
        self.HL = PewterGymGuideBeginAdviceText
        # self.PrintText()
        # Jump to .PewterGymGuideAdviceText
        # .PewterGymGuideBeginAdviceText

        self.HL = PewterGymGuideFreeServiceText
        # self.PrintText()
        # .PewterGymGuideAdviceText

        self.HL = PewterGymGuideAdviceText
        # self.PrintText()
        # Jump to .done
        # .afterBeat

        self.HL = PewterGymGuidePostBattleText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: PewterGymGuidePreAdviceText
        # 	text_far _PewterGymGuidePreAdviceText

        # 	text_end

        # 

        # LABEL: PewterGymGuideBeginAdviceText
        # 	text_far _PewterGymGuideBeginAdviceText

        # 	text_end

        # 

        # LABEL: PewterGymGuideAdviceText
        # 	text_far _PewterGymGuideAdviceText

        # 	text_end

        # 

        # LABEL: PewterGymGuideFreeServiceText
        # 	text_far _PewterGymGuideFreeServiceText

        # 	text_end

        # 

        # LABEL: PewterGymGuidePostBattleText
        # 	text_far _PewterGymGuidePostBattleText

        # 	text_end


