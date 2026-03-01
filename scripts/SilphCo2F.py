class Z80_scripts_SilphCo2F:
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
        # LABEL: SilphCo2F_Script
        # self.SilphCo2FGateCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SilphCo2TrainerHeaders
        self.DE = SilphCo2F_ScriptPointers
        self.A = [wSilphCo2FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSilphCo2FCurScript], a

        return
        # 

        # LABEL: SilphCo2FGateCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = .GateCoordinates
        # self.SilphCo2F_SetCardKeyDoorYScript()
        # self.SilphCo2F_UnlockedDoorEventScript()
        # 	CheckEvent EVENT_SILPH_CO_2_UNLOCKED_DOOR1

        # Jump to nz, .unlock_door1
        # Stack operation: push af
        self.A = 0x54
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 2, 2

        # 	predef ReplaceTileBlock

        # Stack operation: pop af
        # .unlock_door1

        # 	CheckEventAfterBranchReuseA EVENT_SILPH_CO_2_UNLOCKED_DOOR2, EVENT_SILPH_CO_2_UNLOCKED_DOOR1

        # 	ret nz

        self.A = 0x54
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 5, 2

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: .GateCoordinates
        # 	dbmapcoord  2,  2

        # 	dbmapcoord  2,  5

        # 	db -1 ; end

        # 

        # LABEL: SilphCo2F_SetCardKeyDoorYScript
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

        # LABEL: SilphCo2F_UnlockedDoorEventScript
        # 	EventFlagAddress hl, EVENT_SILPH_CO_2_UNLOCKED_DOOR1

        # 	ldh a, [hUnlockedSilphCoDoors]

        self.A = self.A & self.A
        # 	ret z

        # Compare A with $1
        # Jump to nz, .unlock_door1
        # 	SetEventReuseHL EVENT_SILPH_CO_2_UNLOCKED_DOOR1

        return
        # .unlock_door1

        # 	SetEventAfterBranchReuseHL EVENT_SILPH_CO_2_UNLOCKED_DOOR2, EVENT_SILPH_CO_2_UNLOCKED_DOOR1

        return
        # 

        # LABEL: SilphCo2F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SILPHCO2F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SILPHCO2F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SILPHCO2F_END_BATTLE

        # 

        # LABEL: SilphCo2F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo2FSilphWorkerFText, TEXT_SILPHCO2F_SILPH_WORKER_F

        # 	dw_const SilphCo2FScientist1Text,   TEXT_SILPHCO2F_SCIENTIST1

        # 	dw_const SilphCo2FScientist2Text,   TEXT_SILPHCO2F_SCIENTIST2

        # 	dw_const SilphCo2FRocket1Text,      TEXT_SILPHCO2F_ROCKET1

        # 	dw_const SilphCo2FRocket2Text,      TEXT_SILPHCO2F_ROCKET2

        # 

        # LABEL: SilphCo2TrainerHeaders
        # 	def_trainers 2

        # LABEL: SilphCo2TrainerHeader0
        # 	trainer EVENT_BEAT_SILPH_CO_2F_TRAINER_0, 3, SilphCo2FScientist1BattleText, SilphCo2FScientist1EndBattleText, SilphCo2FScientist1AfterBattleText

        # LABEL: SilphCo2TrainerHeader1
        # 	trainer EVENT_BEAT_SILPH_CO_2F_TRAINER_1, 4, SilphCo2FScientist2BattleText, SilphCo2FScientist2EndBattleText, SilphCo2FScientist2AfterBattleText

        # LABEL: SilphCo2TrainerHeader2
        # 	trainer EVENT_BEAT_SILPH_CO_2F_TRAINER_2, 3, SilphCo2FRocket1BattleText, SilphCo2FRocket1EndBattleText, SilphCo2FRocket1AfterBattleText

        # LABEL: SilphCo2TrainerHeader3
        # 	trainer EVENT_BEAT_SILPH_CO_2F_TRAINER_3, 3, SilphCo2FRocket2BattleText, SilphCo2FRocket2EndBattleText, SilphCo2FRocket2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SilphCo2FSilphWorkerFText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_TM36

        # Jump to nz, .already_have_tm
        self.HL = .PleaseTakeThisText
        # self.PrintText()
        # 	lb bc, TM_SELFDESTRUCT, 1

        # self.GiveItem()
        self.HL = .TM36NoRoomText
        # Jump to nc, .print_text
        # 	SetEvent EVENT_GOT_TM36

        self.HL = .ReceivedTM36Text
        # Jump to .print_text
        # .already_have_tm

        self.HL = .TM36ExplanationText
        # .print_text

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .PleaseTakeThisText
        # 	text_far SilphCo2FSilphWorkerFPleaseTakeThisText

        # 	text_end

        # 

        # LABEL: .ReceivedTM36Text
        # 	text_far _SilphCo2FSilphWorkerFReceivedTM36Text

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .TM36ExplanationText
        # 	text_far _SilphCo2FSilphWorkerFTM36ExplanationText

        # 	text_end

        # 

        # LABEL: .TM36NoRoomText
        # 	text_far _SilphCo2FSilphWorkerFTM36NoRoomText

        # 	text_end

        # 

        # LABEL: SilphCo2FScientist1Text
        # 	text_asm

        self.HL = SilphCo2TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo2FScientist2Text
        # 	text_asm

        self.HL = SilphCo2TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo2FRocket1Text
        # 	text_asm

        self.HL = SilphCo2TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo2FRocket2Text
        # 	text_asm

        self.HL = SilphCo2TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo2FScientist1BattleText
        # 	text_far _SilphCo2FScientist1BattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FScientist1EndBattleText
        # 	text_far _SilphCo2FScientist1EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FScientist1AfterBattleText
        # 	text_far _SilphCo2FScientist1AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FScientist2BattleText
        # 	text_far _SilphCo2FScientist2BattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FScientist2EndBattleText
        # 	text_far _SilphCo2FScientist2EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FScientist2AfterBattleText
        # 	text_far _SilphCo2FScientist2AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FRocket1BattleText
        # 	text_far _SilphCo2FRocket1BattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FRocket1EndBattleText
        # 	text_far _SilphCo2FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FRocket1AfterBattleText
        # 	text_far _SilphCo2FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FRocket2BattleText
        # 	text_far _SilphCo2FRocket2BattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FRocket2EndBattleText
        # 	text_far _SilphCo2FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo2FRocket2AfterBattleText
        # 	text_far _SilphCo2FRocket2AfterBattleText

        # 	text_end


