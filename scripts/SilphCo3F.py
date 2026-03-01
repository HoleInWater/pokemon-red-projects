class Z80_scripts_SilphCo3F:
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
        # LABEL: SilphCo3F_Script
        # self.SilphCo3FGateCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SilphCo3TrainerHeaders
        self.DE = SilphCo3F_ScriptPointers
        self.A = [wSilphCo3FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSilphCo3FCurScript], a

        return
        # 

        # LABEL: SilphCo3FGateCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = .GateCoordinates
        # self.SilphCo2F_SetCardKeyDoorYScript()
        # self.SilphCo3F_UnlockedDoorEventScript()
        # 	CheckEvent EVENT_SILPH_CO_3_UNLOCKED_DOOR1

        # Jump to nz, .unlock_door1
        # Stack operation: push af
        self.A = 0x5f
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 4, 4

        # 	predef ReplaceTileBlock

        # Stack operation: pop af
        # .unlock_door1

        # 	CheckEventAfterBranchReuseA EVENT_SILPH_CO_3_UNLOCKED_DOOR2, EVENT_SILPH_CO_3_UNLOCKED_DOOR1

        # 	ret nz

        self.A = 0x5f
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 4, 8

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: .GateCoordinates
        # 	dbmapcoord  4,  4

        # 	dbmapcoord  8,  4

        # 	db -1 ; end

        # 

        # LABEL: SilphCo3F_UnlockedDoorEventScript
        # 	EventFlagAddress hl, EVENT_SILPH_CO_3_UNLOCKED_DOOR1

        # 	ldh a, [hUnlockedSilphCoDoors]

        self.A = self.A & self.A
        # 	ret z

        # Compare A with $1
        # Jump to nz, .unlock_door1
        # 	SetEventReuseHL EVENT_SILPH_CO_3_UNLOCKED_DOOR1

        return
        # .unlock_door1

        # 	SetEventAfterBranchReuseHL EVENT_SILPH_CO_3_UNLOCKED_DOOR2, EVENT_SILPH_CO_3_UNLOCKED_DOOR1

        return
        # 

        # LABEL: SilphCo3F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SILPHCO3F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SILPHCO3F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SILPHCO3F_END_BATTLE

        # 

        # LABEL: SilphCo3F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo3FSilphWorkerMText, TEXT_SILPHCO3F_SILPH_WORKER_M

        # 	dw_const SilphCo3FRocketText,       TEXT_SILPHCO3F_ROCKET

        # 	dw_const SilphCo3FScientistText,    TEXT_SILPHCO3F_SCIENTIST

        # 	dw_const PickUpItemText,            TEXT_SILPHCO3F_HYPER_POTION

        # 

        # LABEL: SilphCo3TrainerHeaders
        # 	def_trainers 2

        # LABEL: SilphCo3TrainerHeader0
        # 	trainer EVENT_BEAT_SILPH_CO_3F_TRAINER_0, 2, SilphCo3FRocketBattleText, SilphCo3FRocketEndBattleText, SilphCo3FRocketAfterBattleText

        # LABEL: SilphCo3TrainerHeader1
        # 	trainer EVENT_BEAT_SILPH_CO_3F_TRAINER_1, 3, SilphCo3FScientistBattleText, SilphCo3FScientistEndBattleText, SilphCo3FScientistAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SilphCo3FSilphWorkerMText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        self.HL = .YouSavedUsText
        # Jump to nz, .beat_giovanni
        self.HL = .WhatShouldIDoText
        # .beat_giovanni

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .WhatShouldIDoText
        # 	text_far _SilphCo3FSilphWorkerMWhatShouldIDoText

        # 	text_end

        # 

        # LABEL: .YouSavedUsText
        # 	text_far _SilphCo3FSilphWorkerMYouSavedUsText

        # 	text_end

        # 

        # LABEL: SilphCo3FRocketText
        # 	text_asm

        self.HL = SilphCo3TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo3FRocketBattleText
        # 	text_far _SilphCo3FRocketBattleText

        # 	text_end

        # 

        # LABEL: SilphCo3FRocketEndBattleText
        # 	text_far _SilphCo3FRocketEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo3FRocketAfterBattleText
        # 	text_far _SilphCo3FRocketAfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo3FScientistText
        # 	text_asm

        self.HL = SilphCo3TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo3FScientistBattleText
        # 	text_far _SilphCo3FScientistBattleText

        # 	text_end

        # 

        # LABEL: SilphCo3FScientistEndBattleText
        # 	text_far _SilphCo3FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo3FScientistAfterBattleText
        # 	text_far _SilphCo3FScientistAfterBattleText

        # 	text_end


