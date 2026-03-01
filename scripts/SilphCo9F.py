class Z80_scripts_SilphCo9F:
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
        # LABEL: SilphCo9F_Script
        # self.SilphCo9FGateCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SilphCo9TrainerHeaders
        self.DE = SilphCo9F_ScriptPointers
        self.A = [wSilphCo9FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSilphCo9FCurScript], a

        return
        # 

        # LABEL: SilphCo9FGateCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = .GateCoordinates
        # self.SilphCo9F_SetCardKeyDoorYScript()
        # self.SilphCo9F_SetUnlockedSilphCoDoorsScript()
        # 	CheckEvent EVENT_SILPH_CO_9_UNLOCKED_DOOR1

        # Jump to nz, .unlock_door1
        # Stack operation: push af
        self.A = 0x5f
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 4, 1

        # 	predef ReplaceTileBlock

        # Stack operation: pop af
        # .unlock_door1

        # 	CheckEventAfterBranchReuseA EVENT_SILPH_CO_9_UNLOCKED_DOOR2, EVENT_SILPH_CO_9_UNLOCKED_DOOR1

        # Jump to nz, .unlock_door2
        # Stack operation: push af
        self.A = 0x54
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 2, 9

        # 	predef ReplaceTileBlock

        # Stack operation: pop af
        # .unlock_door2

        # 	CheckEventAfterBranchReuseA EVENT_SILPH_CO_9_UNLOCKED_DOOR3, EVENT_SILPH_CO_9_UNLOCKED_DOOR2

        # Jump to nz, .unlock_door3
        # Stack operation: push af
        self.A = 0x54
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 5, 9

        # 	predef ReplaceTileBlock

        # Stack operation: pop af
        # .unlock_door3

        # 	CheckEventAfterBranchReuseA EVENT_SILPH_CO_9_UNLOCKED_DOOR4, EVENT_SILPH_CO_9_UNLOCKED_DOOR3

        # 	ret nz

        self.A = 0x5f
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 6, 5

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: .GateCoordinates
        # 	dbmapcoord  1,  4

        # 	dbmapcoord  9,  2

        # 	dbmapcoord  9,  5

        # 	dbmapcoord  5,  6

        # 	db -1 ; end

        # 

        # LABEL: SilphCo9F_SetCardKeyDoorYScript
        # Stack operation: push hl
        self.HL = wCardKeyDoorY
        self.A = [hli]
        self.B = self.A
        self.A = [hl]
        self.C = self.A
        self.A = 0
        # 	ldh [hUnlockedSilphCoDoors], a

        # Stack operation: pop hl
        # .loop_card_key_doors

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .exit_loop
        # Stack operation: push hl
        self.HL = hUnlockedSilphCoDoors
        # 	inc [hl]

        # Stack operation: pop hl
        # Compare A with b
        # Jump to z, .check_door
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop_card_key_doors
        # .check_door

        self.A = [hli]
        # Compare A with c
        # Jump to nz, .loop_card_key_doors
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

        # LABEL: SilphCo9F_SetUnlockedSilphCoDoorsScript
        # 	EventFlagAddress hl, EVENT_SILPH_CO_9_UNLOCKED_DOOR1

        # 	ldh a, [hUnlockedSilphCoDoors]

        self.A = self.A & self.A
        # 	ret z

        # Compare A with $1
        # Jump to nz, .unlock_door1
        # 	SetEventReuseHL EVENT_SILPH_CO_9_UNLOCKED_DOOR1

        return
        # .unlock_door1

        # Compare A with $2
        # Jump to nz, .unlock_door2
        # 	SetEventAfterBranchReuseHL EVENT_SILPH_CO_9_UNLOCKED_DOOR2, EVENT_SILPH_CO_9_UNLOCKED_DOOR1

        return
        # .unlock_door2

        # Compare A with $3
        # Jump to nz, .unlock_door3
        # 	SetEventAfterBranchReuseHL EVENT_SILPH_CO_9_UNLOCKED_DOOR3, EVENT_SILPH_CO_9_UNLOCKED_DOOR1

        return
        # .unlock_door3

        # Compare A with $4
        # 	ret nz

        # 	SetEventAfterBranchReuseHL EVENT_SILPH_CO_9_UNLOCKED_DOOR4, EVENT_SILPH_CO_9_UNLOCKED_DOOR1

        return
        # 

        # LABEL: SilphCo9F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SILPHCO9F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SILPHCO9F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SILPHCO9F_END_BATTLE

        # 

        # LABEL: SilphCo9F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo9FNurseText,     TEXT_SILPHCO9F_NURSE

        # 	dw_const SilphCo9FRocket1Text,   TEXT_SILPHCO9F_ROCKET1

        # 	dw_const SilphCo9FScientistText, TEXT_SILPHCO9F_SCIENTIST

        # 	dw_const SilphCo9FRocket2Text,   TEXT_SILPHCO9F_ROCKET2

        # 

        # LABEL: SilphCo9TrainerHeaders
        # 	def_trainers 2

        # LABEL: SilphCo9TrainerHeader0
        # 	trainer EVENT_BEAT_SILPH_CO_9F_TRAINER_0, 4, SilphCo9FRocket1BattleText, SilphCo9FRocket1EndBattleText, SilphCo9FRocket1AfterBattleText

        # LABEL: SilphCo9TrainerHeader1
        # 	trainer EVENT_BEAT_SILPH_CO_9F_TRAINER_1, 2, SilphCo9FScientistBattleText, SilphCo9FScientistEndBattleText, SilphCo9FScientistAfterBattleText

        # LABEL: SilphCo9TrainerHeader2
        # 	trainer EVENT_BEAT_SILPH_CO_9F_TRAINER_2, 4, SilphCo9FRocket2BattleText, SilphCo9FRocket2EndBattleText, SilphCo9FRocket2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SilphCo9FNurseText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        # Jump to nz, .beat_giovanni
        self.HL = .YouLookTiredText
        # self.PrintText()
        # 	predef HealParty

        # self.GBFadeOutToWhite()
        # self.Delay3()
        # self.GBFadeInFromWhite()
        self.HL = .DontGiveUpText
        # self.PrintText()
        # Jump to .text_script_end
        # .beat_giovanni

        self.HL = .ThankYouText
        # self.PrintText()
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .YouLookTiredText
        # 	text_far SilphCo9FNurseYouLookTiredText

        # 	text_end

        # 

        # LABEL: .DontGiveUpText
        # 	text_far SilphCo9FNurseDontGiveUpText

        # 	text_end

        # 

        # LABEL: .ThankYouText
        # 	text_far SilphCo9FNurseThankYouText

        # 	text_end

        # 

        # LABEL: SilphCo9FRocket1Text
        # 	text_asm

        self.HL = SilphCo9TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo9FScientistText
        # 	text_asm

        self.HL = SilphCo9TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo9FRocket2Text
        # 	text_asm

        self.HL = SilphCo9TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo9FRocket1BattleText
        # 	text_far _SilphCo9FRocket1BattleText

        # 	text_end

        # 

        # LABEL: SilphCo9FRocket1EndBattleText
        # 	text_far _SilphCo9FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo9FRocket1AfterBattleText
        # 	text_far _SilphCo9FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo9FScientistBattleText
        # 	text_far _SilphCo9FScientistBattleText

        # 	text_end

        # 

        # LABEL: SilphCo9FScientistEndBattleText
        # 	text_far _SilphCo9FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo9FScientistAfterBattleText
        # 	text_far _SilphCo9FScientistAfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo9FRocket2BattleText
        # 	text_far _SilphCo9FRocket2BattleText

        # 	text_end

        # 

        # LABEL: SilphCo9FRocket2EndBattleText
        # 	text_far _SilphCo9FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo9FRocket2AfterBattleText
        # 	text_far _SilphCo9FRocket2AfterBattleText

        # 	text_end


