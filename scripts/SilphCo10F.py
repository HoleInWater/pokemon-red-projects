class Z80_scripts_SilphCo10F:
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
        # LABEL: SilphCo10F_Script
        # self.SilphCo10FGateCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SilphCo10TrainerHeaders
        self.DE = SilphCo10F_ScriptPointers
        self.A = [wSilphCo10FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSilphCo10FCurScript], a

        return
        # 

        # LABEL: SilphCo10FGateCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = .GateCoordinates
        # self.SilphCo2F_SetCardKeyDoorYScript()
        # self.SilphCo10F_SetUnlockedSilphCoDoorsScript()
        # 	CheckEvent EVENT_SILPH_CO_10_UNLOCKED_DOOR

        # 	ret nz

        self.A = 0x54
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 4, 5

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: .GateCoordinates
        # 	dbmapcoord  5,  4

        # 	db -1 ; end

        # 

        # LABEL: SilphCo10F_SetUnlockedSilphCoDoorsScript
        # 	ldh a, [hUnlockedSilphCoDoors]

        self.A = self.A & self.A
        # 	ret z

        # 	SetEvent EVENT_SILPH_CO_10_UNLOCKED_DOOR

        return
        # 

        # LABEL: SilphCo10F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SILPHCO10F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SILPHCO10F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SILPHCO10F_END_BATTLE

        # 

        # LABEL: SilphCo10F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo10FRocketText,       TEXT_SILPHCO10F_ROCKET

        # 	dw_const SilphCo10FScientistText,    TEXT_SILPHCO10F_SCIENTIST

        # 	dw_const SilphCo10FSilphWorkerFText, TEXT_SILPHCO10F_SILPH_WORKER_F

        # 	dw_const PickUpItemText,             TEXT_SILPHCO10F_TM_EARTHQUAKE

        # 	dw_const PickUpItemText,             TEXT_SILPHCO10F_RARE_CANDY

        # 	dw_const PickUpItemText,             TEXT_SILPHCO10F_CARBOS

        # 

        # LABEL: SilphCo10TrainerHeaders
        # 	def_trainers

        # LABEL: SilphCo10TrainerHeader0
        # 	trainer EVENT_BEAT_SILPH_CO_10F_TRAINER_0, 3, SilphCo10FRocketBattleText, SilphCo10FRocketEndBattleText, SilphCo10FRocketAfterBattleText

        # LABEL: SilphCo10TrainerHeader1
        # 	trainer EVENT_BEAT_SILPH_CO_10F_TRAINER_1, 4, SilphCo10FScientistBattleText, SilphCo10FScientistEndBattleText, SilphCo10FScientistAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SilphCo10FRocketText
        # 	text_asm

        self.HL = SilphCo10TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo10FScientistText
        # 	text_asm

        self.HL = SilphCo10TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo10FSilphWorkerFText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        self.HL = .QuietAboutMyCryingText
        # Jump to nz, .beat_giovanni
        self.HL = .ImScaredText
        # .beat_giovanni

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .ImScaredText
        # 	text_far _SilphCo10FSilphWorkerFImScaredText

        # 	text_end

        # 

        # LABEL: .QuietAboutMyCryingText
        # 	text_far _SilphCo10FSilphWorkerFQuietAboutMyCryingText

        # 	text_end

        # 

        # LABEL: SilphCo10FRocketBattleText
        # 	text_far _SilphCo10FRocketBattleText

        # 	text_end

        # 

        # LABEL: SilphCo10FRocketEndBattleText
        # 	text_far _SilphCo10FRocketEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo10FRocketAfterBattleText
        # 	text_far _SilphCo10FRocketAfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo10FScientistBattleText
        # 	text_far _SilphCo10FScientistBattleText

        # 	text_end

        # 

        # LABEL: SilphCo10FScientistEndBattleText
        # 	text_far _SilphCo10FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo10FScientistAfterBattleText
        # 	text_far _SilphCo10FScientistAfterBattleText

        # 	text_end


