class Z80_scripts_SilphCo5F:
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
        # LABEL: SilphCo5F_Script
        # self.SilphCo5FGateCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SilphCo5TrainerHeaders
        self.DE = SilphCo5F_ScriptPointers
        self.A = [wSilphCo5FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSilphCo5FCurScript], a

        return
        # 

        # LABEL: SilphCo5FGateCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = .GateCoordinates
        # self.SilphCo4F_SetCardKeyDoorYScript()
        # self.SilphCo5F_SetUnlockedSilphCoDoorsScript()
        # 	CheckEvent EVENT_SILPH_CO_5_UNLOCKED_DOOR1

        # Jump to nz, .unlock_door1
        # Stack operation: push af
        self.A = 0x5f
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 2, 3

        # 	predef ReplaceTileBlock

        # Stack operation: pop af
        # .unlock_door1

        # 	CheckEventAfterBranchReuseA EVENT_SILPH_CO_5_UNLOCKED_DOOR2, EVENT_SILPH_CO_5_UNLOCKED_DOOR1

        # Jump to nz, .unlock_door2
        # Stack operation: push af
        self.A = 0x5f
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 6, 3

        # 	predef ReplaceTileBlock

        # Stack operation: pop af
        # .unlock_door2

        # 	CheckEventAfterBranchReuseA EVENT_SILPH_CO_5_UNLOCKED_DOOR3, EVENT_SILPH_CO_5_UNLOCKED_DOOR2

        # 	ret nz

        self.A = 0x5f
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 5, 7

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: .GateCoordinates
        # 	dbmapcoord  3,  2

        # 	dbmapcoord  3,  6

        # 	dbmapcoord  7,  5

        # 	db -1 ; end

        # 

        # LABEL: SilphCo5F_SetUnlockedSilphCoDoorsScript
        # 	EventFlagAddress hl, EVENT_SILPH_CO_5_UNLOCKED_DOOR1

        # 	ldh a, [hUnlockedSilphCoDoors]

        self.A = self.A & self.A
        # 	ret z

        # Compare A with $1
        # Jump to nz, .unlock_door1
        # 	SetEventReuseHL EVENT_SILPH_CO_5_UNLOCKED_DOOR1

        return
        # .unlock_door1

        # Compare A with $2
        # Jump to nz, .unlock_door2
        # 	SetEventAfterBranchReuseHL EVENT_SILPH_CO_5_UNLOCKED_DOOR2, EVENT_SILPH_CO_5_UNLOCKED_DOOR1

        return
        # .unlock_door2

        # 	SetEventAfterBranchReuseHL EVENT_SILPH_CO_5_UNLOCKED_DOOR3, EVENT_SILPH_CO_5_UNLOCKED_DOOR1

        return
        # 

        # LABEL: SilphCo5F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SILPHCO5F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SILPHCO5F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SILPHCO5F_END_BATTLE

        # 

        # LABEL: SilphCo5F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo5FSilphWorkerMText,   TEXT_SILPHCO5F_SILPH_WORKER_M

        # 	dw_const SilphCo5FRocket1Text,        TEXT_SILPHCO5F_ROCKET1

        # 	dw_const SilphCo5FScientistText,      TEXT_SILPHCO5F_SCIENTIST

        # 	dw_const SilphCo5FRockerText,         TEXT_SILPHCO5F_ROCKER

        # 	dw_const SilphCo5FRocket2Text,        TEXT_SILPHCO5F_ROCKET2

        # 	dw_const PickUpItemText,              TEXT_SILPHCO5F_TM_TAKE_DOWN

        # 	dw_const PickUpItemText,              TEXT_SILPHCO5F_PROTEIN

        # 	dw_const PickUpItemText,              TEXT_SILPHCO5F_CARD_KEY

        # 	dw_const SilphCo5FPokemonReport1Text, TEXT_SILPHCO5F_POKEMON_REPORT1

        # 	dw_const SilphCo5FPokemonReport2Text, TEXT_SILPHCO5F_POKEMON_REPORT2

        # 	dw_const SilphCo5FPokemonReport3Text, TEXT_SILPHCO5F_POKEMON_REPORT3

        # 

        # LABEL: SilphCo5TrainerHeaders
        # 	def_trainers 2

        # LABEL: SilphCo5TrainerHeader0
        # 	trainer EVENT_BEAT_SILPH_CO_5F_TRAINER_0, 1, SilphCo5FRocket1BattleText, SilphCo5FRocket1EndBattleText, SilphCo5FRocket1AfterBattleText

        # LABEL: SilphCo5TrainerHeader1
        # 	trainer EVENT_BEAT_SILPH_CO_5F_TRAINER_1, 2, SilphCo5FScientistBattleText, SilphCo5FScientistEndBattleText, SilphCo5FScientistAfterBattleText

        # LABEL: SilphCo5TrainerHeader2
        # 	trainer EVENT_BEAT_SILPH_CO_5F_TRAINER_2, 4, SilphCo5FRockerBattleText, SilphCo5FRockerEndBattleText, SilphCo5FRockerAfterBattleText

        # LABEL: SilphCo5TrainerHeader3
        # 	trainer EVENT_BEAT_SILPH_CO_5F_TRAINER_3, 3, SilphCo5FRocket2BattleText, SilphCo5FRocket2EndBattleText, SilphCo5FRocket2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SilphCo5FSilphWorkerMText
        # 	text_asm

        self.HL = .ThatsYouRightText
        self.DE = .YoureOurHeroText
        # self.SilphCo6FBeatGiovanniPrintDEOrPrintHLScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: .ThatsYouRightText
        # 	text_far _SilphCo5FSilphWorkerMThatsYouRightText

        # 	text_end

        # 

        # LABEL: .YoureOurHeroText
        # 	text_far _SilphCo5FSilphWorkerMYoureOurHeroText

        # 	text_end

        # 

        # LABEL: SilphCo5FRocket1Text
        # 	text_asm

        self.HL = SilphCo5TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo5FRocket1BattleText
        # 	text_far _SilphCo5FRocket1BattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FRocket1EndBattleText
        # 	text_far _SilphCo5FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FRocket1AfterBattleText
        # 	text_far _SilphCo5FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FScientistText
        # 	text_asm

        self.HL = SilphCo5TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo5FScientistBattleText
        # 	text_far _SilphCo5FScientistBattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FScientistEndBattleText
        # 	text_far _SilphCo5FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FScientistAfterBattleText
        # 	text_far _SilphCo5FScientistAfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FRockerText
        # 	text_asm

        self.HL = SilphCo5TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo5FRockerBattleText
        # 	text_far _SilphCo5FRockerBattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FRockerEndBattleText
        # 	text_far _SilphCo5FRockerEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FRockerAfterBattleText
        # 	text_far _SilphCo5FRockerAfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FRocket2Text
        # 	text_asm

        self.HL = SilphCo5TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo5FRocket2BattleText
        # 	text_far _SilphCo5FRocket2BattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FRocket2EndBattleText
        # 	text_far _SilphCo5FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FRocket2AfterBattleText
        # 	text_far _SilphCo5FRocket2AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo5FPokemonReport1Text
        # 	text_far _SilphCo5FPokemonReport1Text

        # 	text_end

        # 

        # LABEL: SilphCo5FPokemonReport2Text
        # 	text_far _SilphCo5FPokemonReport2Text

        # 	text_end

        # 

        # LABEL: SilphCo5FPokemonReport3Text
        # 	text_far _SilphCo5FPokemonReport3Text

        # 	text_end


