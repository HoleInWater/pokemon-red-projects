class Z80_scripts_SilphCo6F:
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
        # LABEL: SilphCo6F_Script
        # self.SilphCo6F_GateCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SilphCo6TrainerHeaders
        self.DE = SilphCo6F_ScriptPointers
        self.A = [wSilphCo6FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSilphCo6FCurScript], a

        return
        # 

        # LABEL: SilphCo6F_GateCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = .GateCoordinates
        # self.SilphCo4F_SetCardKeyDoorYScript()
        # self.SilphCo6F_UnlockedDoorEventScript()
        # 	CheckEvent EVENT_SILPH_CO_6_UNLOCKED_DOOR

        # 	ret nz

        self.A = 0x5f
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 6, 2

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: .GateCoordinates
        # 	dbmapcoord  2,  6

        # 	db -1 ; end

        # 

        # LABEL: SilphCo6F_UnlockedDoorEventScript
        # 	ldh a, [hUnlockedSilphCoDoors]

        self.A = self.A & self.A
        # 	ret z

        # 	SetEvent EVENT_SILPH_CO_6_UNLOCKED_DOOR

        return
        # 

        # LABEL: SilphCo6F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SILPHCO6F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SILPHCO6F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SILPHCO6F_END_BATTLE

        # 

        # LABEL: SilphCo6F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo6FSilphWorkerM1Text, TEXT_SILPHCO6F_SILPH_WORKER_M1

        # 	dw_const SilphCo6FSilphWorkerM2Text, TEXT_SILPHCO6F_SILPH_WORKER_M2

        # 	dw_const SilphCo6FSilphWorkerF1Text, TEXT_SILPHCO6F_SILPH_WORKER_F1

        # 	dw_const SilphCo6FSilphWorkerF2Text, TEXT_SILPHCO6F_SILPH_WORKER_F2

        # 	dw_const SilphCo6FSilphWorkerM3Text, TEXT_SILPHCO6F_SILPH_WORKER_M3

        # 	dw_const SilphCo6FRocket1Text,       TEXT_SILPHCO6F_ROCKET1

        # 	dw_const SilphCo6FScientistText,     TEXT_SILPHCO6F_SCIENTIST

        # 	dw_const SilphCo6FRocket2Text,       TEXT_SILPHCO6F_ROCKET2

        # 	dw_const PickUpItemText,             TEXT_SILPHCO6F_HP_UP

        # 	dw_const PickUpItemText,             TEXT_SILPHCO6F_X_ACCURACY

        # 

        # LABEL: SilphCo6TrainerHeaders
        # 	def_trainers 6

        # LABEL: SilphCo6TrainerHeader0
        # 	trainer EVENT_BEAT_SILPH_CO_6F_TRAINER_0, 2, SilphCo6FRocket1BattleText, SilphCo6FRocket1EndBattleText, SilphCo6FRocket1AfterBattleText

        # LABEL: SilphCo6TrainerHeader1
        # 	trainer EVENT_BEAT_SILPH_CO_6F_TRAINER_1, 3, SilphCo6FScientistBattleText, SilphCo6FScientistEndBattleText, SilphCo6FScientistAfterBattleText

        # LABEL: SilphCo6TrainerHeader2
        # 	trainer EVENT_BEAT_SILPH_CO_6F_TRAINER_2, 2, SilphCo6FRocket2BattleText, SilphCo6FRocket2EndBattleText, SilphCo6FRocket2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SilphCo6FBeatGiovanniPrintDEOrPrintHLScript
        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        # Jump to nz, .beat_giovanni
        # Jump to .print_text
        # .beat_giovanni

        self.H = self.D
        self.L = self.E
        # .print_text

        # Jump to PrintText
        # 

        # LABEL: SilphCo6FSilphWorkerM1Text
        # 	text_asm

        self.HL = .TookOverTheBuildingText
        self.DE = .BackToWorkText
        # self.SilphCo6FBeatGiovanniPrintDEOrPrintHLScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: .TookOverTheBuildingText
        # 	text_far _SilphCo6FSilphWorkerM1TookOverTheBuildingText

        # 	text_end

        # 

        # LABEL: .BackToWorkText
        # 	text_far _SilphCo6FSilphWorkerM1BackToWorkText

        # 	text_end

        # 

        # LABEL: SilphCo6FSilphWorkerM2Text
        # 	text_asm

        self.HL = .HelpMePleaseText
        self.DE = .WeGotEngagedText
        # self.SilphCo6FBeatGiovanniPrintDEOrPrintHLScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: .HelpMePleaseText
        # 	text_far _SilphCo6FSilphWorkerMHelpMePleaseText

        # 	text_end

        # 

        # LABEL: .WeGotEngagedText
        # 	text_far _SilphCo6FSilphWorkerMWeGotEngagedText

        # 	text_end

        # 

        # LABEL: SilphCo6FSilphWorkerF1Text
        # 	text_asm

        self.HL = .SuchACowardText
        self.DE = .HaveToMarryHimText
        # self.SilphCo6FBeatGiovanniPrintDEOrPrintHLScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: .SuchACowardText
        # 	text_far _SilphCo6FSilphWorkerF1SuchACowardText

        # 	text_end

        # 

        # LABEL: .HaveToMarryHimText
        # 	text_far _SilphCo6FSilphWorkerF1HaveToMarryHimText

        # 	text_end

        # 

        # LABEL: SilphCo6FSilphWorkerF2Text
        # 	text_asm

        self.HL = .TeamRocketConquerWorldText
        self.DE = .TeamRocketRanText
        # self.SilphCo6FBeatGiovanniPrintDEOrPrintHLScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: .TeamRocketConquerWorldText
        # 	text_far _SilphCo6FSilphWorkerF2TeamRocketConquerWorldText

        # 	text_end

        # 

        # LABEL: .TeamRocketRanText
        # 	text_far _SilphCo6FSilphWorkerF2TeamRocketRanText

        # 	text_end

        # 

        # LABEL: SilphCo6FSilphWorkerM3Text
        # 	text_asm

        self.HL = .TargetedSilphText
        self.DE = .WorkForSilphText
        # self.SilphCo6FBeatGiovanniPrintDEOrPrintHLScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: .TargetedSilphText
        # 	text_far _SilphCo6FSilphWorkerM3TargetedSilphText

        # 	text_end

        # 

        # LABEL: .WorkForSilphText
        # 	text_far _SilphCo6FSilphWorkerM3WorkForSilphText

        # 	text_end

        # 

        # LABEL: SilphCo6FRocket1Text
        # 	text_asm

        self.HL = SilphCo6TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo6FRocket1BattleText
        # 	text_far _SilphCo6FRocket1BattleText

        # 	text_end

        # 

        # LABEL: SilphCo6FRocket1EndBattleText
        # 	text_far _SilphCo6FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo6FRocket1AfterBattleText
        # 	text_far _SilphCo6FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo6FScientistText
        # 	text_asm

        self.HL = SilphCo6TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo6FScientistBattleText
        # 	text_far _SilphCo6FScientistBattleText

        # 	text_end

        # 

        # LABEL: SilphCo6FScientistEndBattleText
        # 	text_far _SilphCo6FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo6FScientistAfterBattleText
        # 	text_far _SilphCo6FScientistAfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo6FRocket2Text
        # 	text_asm

        self.HL = SilphCo6TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo6FRocket2BattleText
        # 	text_far _SilphCo6FRocket2BattleText

        # 	text_end

        # 

        # LABEL: SilphCo6FRocket2EndBattleText
        # 	text_far _SilphCo6FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo6FRocket2AfterBattleText
        # 	text_far _SilphCo6FRocket2AfterBattleText

        # 	text_end


