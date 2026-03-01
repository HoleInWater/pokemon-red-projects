class Z80_scripts_SilphCo4F:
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
        # LABEL: SilphCo4F_Script
        # self.SilphCo4FGateCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SilphCo4TrainerHeaders
        self.DE = SilphCo4F_ScriptPointers
        self.A = [wSilphCo4FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSilphCo4FCurScript], a

        return
        # 

        # LABEL: SilphCo4FGateCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = .GateCoordinates
        # self.SilphCo4F_SetCardKeyDoorYScript()
        # self.SilphCo4FUnlockedDoorEventScript()
        # 	CheckEvent EVENT_SILPH_CO_4_UNLOCKED_DOOR1

        # Jump to nz, .unlock_door1
        # Stack operation: push af
        self.A = 0x54
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 6, 2

        # 	predef ReplaceTileBlock

        # Stack operation: pop af
        # .unlock_door1

        # 	CheckEventAfterBranchReuseA EVENT_SILPH_CO_4_UNLOCKED_DOOR2, EVENT_SILPH_CO_4_UNLOCKED_DOOR1

        # 	ret nz

        self.A = 0x54
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 4, 6

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: .GateCoordinates
        # 	dbmapcoord  2,  6

        # 	dbmapcoord  6,  4

        # 	db -1 ; end

        # 

        # LABEL: SilphCo4F_SetCardKeyDoorYScript
        # Stack operation: push hl
        self.HL = wCardKeyDoorY
        self.A = [hli]
        self.B = self.A
        self.A = [hl]
        self.C = self.A
        self.A = 0
        # 	ldh [hUnlockedSilphCoDoors], a

        # Stack operation: pop hl
        # .loop_check_doors

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .exit_loop
        # Stack operation: push hl
        self.HL = hUnlockedSilphCoDoors
        # 	inc [hl]

        # Stack operation: pop hl
        # Compare A with b
        # Jump to z, .check_y_coord
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop_check_doors
        # .check_y_coord

        self.A = [hli]
        # Compare A with c
        # Jump to nz, .loop_check_doors
        self.HL = wCardKeyDoorY
        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], a

        return
        # .exit_loop

        self.A = 0
        # 	ldh [hUnlockedSilphCoDoors], a

        return
        # 

        # LABEL: SilphCo4FUnlockedDoorEventScript
        # 	EventFlagAddress hl, EVENT_SILPH_CO_4_UNLOCKED_DOOR1

        # 	ldh a, [hUnlockedSilphCoDoors]

        self.A = self.A & self.A
        # 	ret z

        # Compare A with $1
        # Jump to nz, .unlock_door1
        # 	SetEventReuseHL EVENT_SILPH_CO_4_UNLOCKED_DOOR1

        return
        # .unlock_door1

        # 	SetEventAfterBranchReuseHL EVENT_SILPH_CO_4_UNLOCKED_DOOR2, EVENT_SILPH_CO_4_UNLOCKED_DOOR1

        return
        # 

        # LABEL: SilphCo4F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SILPHCO4F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SILPHCO4F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SILPHCO4F_END_BATTLE

        # 

        # LABEL: SilphCo4F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo4FSilphWorkerMText, TEXT_SILPHCO4F_SILPH_WORKER_M

        # 	dw_const SilphCo4FRocket1Text,      TEXT_SILPHCO4F_ROCKET1

        # 	dw_const SilphCo4FScientistText,    TEXT_SILPHCO4F_SCIENTIST

        # 	dw_const SilphCo4FRocket2Text,      TEXT_SILPHCO4F_ROCKET2

        # 	dw_const PickUpItemText,            TEXT_SILPHCO4F_FULL_HEAL

        # 	dw_const PickUpItemText,            TEXT_SILPHCO4F_MAX_REVIVE

        # 	dw_const PickUpItemText,            TEXT_SILPHCO4F_ESCAPE_ROPE

        # 

        # LABEL: SilphCo4TrainerHeaders
        # 	def_trainers 2

        # LABEL: SilphCo4TrainerHeader0
        # 	trainer EVENT_BEAT_SILPH_CO_4F_TRAINER_0, 4, SilphCo4FRocket1BattleText, SilphCo4FRocket1EndBattleText, SilphCo4FRocket1AfterBattleText

        # LABEL: SilphCo4TrainerHeader1
        # 	trainer EVENT_BEAT_SILPH_CO_4F_TRAINER_1, 3, SilphCo4FScientistBattleText, SilphCo4FScientistEndBattleText, SilphCo4FScientistAfterBattleText

        # LABEL: SilphCo4TrainerHeader2
        # 	trainer EVENT_BEAT_SILPH_CO_4F_TRAINER_2, 4, SilphCo4FRocket2BattleText, SilphCo4FRocket2EndBattleText, SilphCo4FRocket2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SilphCo4FSilphWorkerMText
        # 	text_asm

        self.HL = .ImHidingText
        self.DE = .TeamRocketIsGoneText
        # self.SilphCo6FBeatGiovanniPrintDEOrPrintHLScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: .ImHidingText
        # 	text_far _SilphCo4FSilphWorkerMImHidingText

        # 	text_end

        # 

        # LABEL: .TeamRocketIsGoneText
        # 	text_far _SilphCo4FSilphWorkerMTeamRocketIsGoneText

        # 	text_end

        # 

        # LABEL: SilphCo4FRocket1Text
        # 	text_asm

        self.HL = SilphCo4TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo4FRocket1BattleText
        # 	text_far _SilphCo4FRocket1BattleText

        # 	text_end

        # 

        # LABEL: SilphCo4FRocket1EndBattleText
        # 	text_far _SilphCo4FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo4FRocket1AfterBattleText
        # 	text_far _SilphCo4FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo4FScientistText
        # 	text_asm

        self.HL = SilphCo4TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo4FScientistBattleText
        # 	text_far _SilphCo4FScientistBattleText

        # 	text_end

        # 

        # LABEL: SilphCo4FScientistEndBattleText
        # 	text_far _SilphCo4FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo4FScientistAfterBattleText
        # 	text_far _SilphCo4FScientistAfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo4FRocket2Text
        # 	text_asm

        self.HL = SilphCo4TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo4FRocket2BattleText
        # 	text_far _SilphCo4FRocket2BattleText

        # 	text_end

        # 

        # LABEL: SilphCo4FRocket2EndBattleText
        # 	text_far _SilphCo4FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo4FRocket2AfterBattleText
        # 	text_far _SilphCo4FRocket2AfterBattleText

        # 	text_end


