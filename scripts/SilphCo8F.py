class Z80_scripts_SilphCo8F:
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
        # LABEL: SilphCo8F_Script
        # self.SilphCo8FGateCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SilphCo8TrainerHeaders
        self.DE = SilphCo8F_ScriptPointers
        self.A = [wSilphCo8FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSilphCo8FCurScript], a

        return
        # 

        # LABEL: SilphCo8FGateCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = .GateCoordinates
        # self.SilphCo8F_SetCardKeyDoorYScript()
        # self.SilphCo8F_UnlockedDoorEventScript()
        # 	CheckEvent EVENT_SILPH_CO_8_UNLOCKED_DOOR

        # 	ret nz

        self.A = 0x5f
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 4, 3

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: .GateCoordinates
        # 	dbmapcoord  3,  4

        # 	db -1 ; end

        # 

        # LABEL: SilphCo8F_SetCardKeyDoorYScript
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

        # LABEL: SilphCo8F_UnlockedDoorEventScript
        # 	ldh a, [hUnlockedSilphCoDoors]

        self.A = self.A & self.A
        # 	ret z

        # 	SetEvent EVENT_SILPH_CO_8_UNLOCKED_DOOR

        return
        # 

        # LABEL: SilphCo8F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SILPHCO8F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SILPHCO8F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SILPHCO8F_END_BATTLE

        # 

        # LABEL: SilphCo8F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo8FSilphWorkerMText, TEXT_SILPHCO8F_SILPH_WORKER_M

        # 	dw_const SilphCo8FRocket1Text,      TEXT_SILPHCO8F_ROCKET1

        # 	dw_const SilphCo8FScientistText,    TEXT_SILPHCO8F_SCIENTIST

        # 	dw_const SilphCo8FRocket2Text,      TEXT_SILPHCO8F_ROCKET2

        # 

        # LABEL: SilphCo8TrainerHeaders
        # 	def_trainers 2

        # LABEL: SilphCo8TrainerHeader0
        # 	trainer EVENT_BEAT_SILPH_CO_8F_TRAINER_0, 4, SilphCo8FRocket1BattleText, SilphCo8FRocket1EndBattleText, SilphCo8FRocket1AfterBattleText

        # LABEL: SilphCo8TrainerHeader1
        # 	trainer EVENT_BEAT_SILPH_CO_8F_TRAINER_1, 4, SilphCo8FScientistBattleText, SilphCo8FScientistEndBattleText, SilphCo8FScientistAfterBattleText

        # LABEL: SilphCo8TrainerHeader2
        # 	trainer EVENT_BEAT_SILPH_CO_8F_TRAINER_2, 4, SilphCo8FRocket2BattleText, SilphCo8FRocket2EndBattleText, SilphCo8FRocket2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SilphCo8FSilphWorkerMText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        self.HL = .ThanksForSavingUsText
        # Jump to nz, .beat_giovanni
        self.HL = .SilphIsFinishedText
        # .beat_giovanni

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .SilphIsFinishedText
        # 	text_far __SilphCo8FSilphWorkerMThanksForSavingUsText

        # 	text_end

        # 

        # LABEL: .ThanksForSavingUsText
        # 	text_far _SilphCo8FSilphWorkerMThanksForSavingUsText

        # 	text_end

        # 

        # LABEL: SilphCo8FRocket1Text
        # 	text_asm

        self.HL = SilphCo8TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo8FScientistText
        # 	text_asm

        self.HL = SilphCo8TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo8FRocket2Text
        # 	text_asm

        self.HL = SilphCo8TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo8FRocket1BattleText
        # 	text_far _SilphCo8FRocket1BattleText

        # 	text_end

        # 

        # LABEL: SilphCo8FRocket1EndBattleText
        # 	text_far _SilphCo8FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo8FRocket1AfterBattleText
        # 	text_far _SilphCo8FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo8FScientistBattleText
        # 	text_far _SilphCo8FScientistBattleText

        # 	text_end

        # 

        # LABEL: SilphCo8FScientistEndBattleText
        # 	text_far _SilphCo8FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo8FScientistAfterBattleText
        # 	text_far _SilphCo8FScientistAfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo8FRocket2BattleText
        # 	text_far _SilphCo8FRocket2BattleText

        # 	text_end

        # 

        # LABEL: SilphCo8FRocket2EndBattleText
        # 	text_far _SilphCo8FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo8FRocket2AfterBattleText
        # 	text_far _SilphCo8FRocket2AfterBattleText

        # 	text_end


