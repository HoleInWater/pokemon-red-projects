class Z80_scripts_VictoryRoad2F:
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
        # LABEL: VictoryRoad2F_Script
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # self.nz, VictoryRoad2FResetBoulderEventScript()
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # self.nz, VictoryRoad2FCheckBoulderEventScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = VictoryRoad2TrainerHeaders
        self.DE = VictoryRoad2F_ScriptPointers
        self.A = [wVictoryRoad2FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wVictoryRoad2FCurScript], a

        return
        # 

        # LABEL: VictoryRoad2FResetBoulderEventScript
        # 	ResetEvent EVENT_VICTORY_ROAD_1_BOULDER_ON_SWITCH

        # ; fallthrough

        # LABEL: VictoryRoad2FCheckBoulderEventScript
        # 	CheckEvent EVENT_VICTORY_ROAD_2_BOULDER_ON_SWITCH1

        # Jump to z, .not_on_switch
        # Stack operation: push af
        self.A = 0x15
        # 	lb bc, 4, 3

        # self.VictoryRoad2FReplaceTileBlockScript()
        # Stack operation: pop af
        # .not_on_switch

        # 	CheckEventReuseA EVENT_VICTORY_ROAD_2_BOULDER_ON_SWITCH2

        # 	ret z

        self.A = 0x1d
        # 	lb bc, 7, 11

        # LABEL: VictoryRoad2FReplaceTileBlockScript
        # 	ld [wNewTileBlockID], a

        # 	predef ReplaceTileBlock

        return
        # 

        # LABEL: VictoryRoad2F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const VictoryRoad2FDefaultScript,            SCRIPT_VICTORYROAD2F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_VICTORYROAD2F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_VICTORYROAD2F_END_BATTLE

        # 

        # LABEL: VictoryRoad2FDefaultScript
        self.HL = .SwitchCoords
        # self.CheckBoulderCoords()
        # Jump to nc, CheckFightingMapTrainers
        # 	EventFlagAddress hl, EVENT_VICTORY_ROAD_2_BOULDER_ON_SWITCH1

        self.A = [wCoordIndex]
        # Compare A with $2
        # Jump to z, .second_switch
        # 	CheckEventReuseHL EVENT_VICTORY_ROAD_2_BOULDER_ON_SWITCH1

        # 	SetEventReuseHL EVENT_VICTORY_ROAD_2_BOULDER_ON_SWITCH1

        # 	ret nz

        # Jump to .set_script_flag
        # .second_switch

        # 	CheckEventAfterBranchReuseHL EVENT_VICTORY_ROAD_2_BOULDER_ON_SWITCH2, EVENT_VICTORY_ROAD_2_BOULDER_ON_SWITCH1

        # 	SetEventReuseHL EVENT_VICTORY_ROAD_2_BOULDER_ON_SWITCH2

        # 	ret nz

        # .set_script_flag

        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        return
        # 

        # LABEL: .SwitchCoords
        # 	dbmapcoord  1, 16

        # 	dbmapcoord  9, 16

        # 	db -1 ; end

        # 

        # LABEL: VictoryRoad2F_TextPointers
        # 	def_text_pointers

        # 	dw_const VictoryRoad2FHikerText,        TEXT_VICTORYROAD2F_HIKER

        # 	dw_const VictoryRoad2FSuperNerd1Text,   TEXT_VICTORYROAD2F_SUPER_NERD1

        # 	dw_const VictoryRoad2FCooltrainerMText, TEXT_VICTORYROAD2F_COOLTRAINER_M

        # 	dw_const VictoryRoad2FSuperNerd2Text,   TEXT_VICTORYROAD2F_SUPER_NERD2

        # 	dw_const VictoryRoad2FSuperNerd3Text,   TEXT_VICTORYROAD2F_SUPER_NERD3

        # 	dw_const VictoryRoad2FMoltresText,      TEXT_VICTORYROAD2F_MOLTRES

        # 	dw_const PickUpItemText,                TEXT_VICTORYROAD2F_TM_SUBMISSION

        # 	dw_const PickUpItemText,                TEXT_VICTORYROAD2F_FULL_HEAL

        # 	dw_const PickUpItemText,                TEXT_VICTORYROAD2F_TM_MEGA_KICK

        # 	dw_const PickUpItemText,                TEXT_VICTORYROAD2F_GUARD_SPEC

        # 	dw_const BoulderText,                   TEXT_VICTORYROAD2F_BOULDER1

        # 	dw_const BoulderText,                   TEXT_VICTORYROAD2F_BOULDER2

        # 	dw_const BoulderText,                   TEXT_VICTORYROAD2F_BOULDER3

        # 

        # LABEL: VictoryRoad2TrainerHeaders
        # 	def_trainers

        # LABEL: VictoryRoad2TrainerHeader0
        # 	trainer EVENT_BEAT_VICTORY_ROAD_2_TRAINER_0, 4, VictoryRoad2FHikerBattleText, VictoryRoad2FHikerEndBattleText, VictoryRoad2FHikerAfterBattleText

        # LABEL: VictoryRoad2TrainerHeader1
        # 	trainer EVENT_BEAT_VICTORY_ROAD_2_TRAINER_1, 3, VictoryRoad2FSuperNerd1BattleText, VictoryRoad2FSuperNerd1EndBattleText, VictoryRoad2FSuperNerd1AfterBattleText

        # LABEL: VictoryRoad2TrainerHeader2
        # 	trainer EVENT_BEAT_VICTORY_ROAD_2_TRAINER_2, 3, VictoryRoad2FCooltrainerMBattleText, VictoryRoad2FCooltrainerMEndBattleText, VictoryRoad2FCooltrainerMAfterBattleText

        # LABEL: VictoryRoad2TrainerHeader3
        # 	trainer EVENT_BEAT_VICTORY_ROAD_2_TRAINER_3, 1, VictoryRoad2FSuperNerd2BattleText, VictoryRoad2FSuperNerd2EndBattleText, VictoryRoad2FSuperNerd2AfterBattleText

        # LABEL: VictoryRoad2TrainerHeader4
        # 	trainer EVENT_BEAT_VICTORY_ROAD_2_TRAINER_4, 3, VictoryRoad2FSuperNerd3BattleText, VictoryRoad2FSuperNerd3EndBattleText, VictoryRoad2FSuperNerd3AfterBattleText

        # LABEL: MoltresTrainerHeader
        # 	trainer EVENT_BEAT_MOLTRES, 0, VictoryRoad2FMoltresBattleText, VictoryRoad2FMoltresBattleText, VictoryRoad2FMoltresBattleText

        # 	db -1 ; end

        # 

        # LABEL: VictoryRoad2FHikerText
        # 	text_asm

        self.HL = VictoryRoad2TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad2FSuperNerd1Text
        # 	text_asm

        self.HL = VictoryRoad2TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad2FCooltrainerMText
        # 	text_asm

        self.HL = VictoryRoad2TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad2FSuperNerd2Text
        # 	text_asm

        self.HL = VictoryRoad2TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad2FSuperNerd3Text
        # 	text_asm

        self.HL = VictoryRoad2TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad2FMoltresText
        # 	text_asm

        self.HL = MoltresTrainerHeader
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad2FMoltresBattleText
        # 	text_far _VictoryRoad2FMoltresBattleText

        # 	text_asm

        self.A = MOLTRES
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad2FHikerBattleText
        # 	text_far _VictoryRoad2FHikerBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FHikerEndBattleText
        # 	text_far _VictoryRoad2FHikerEndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FHikerAfterBattleText
        # 	text_far _VictoryRoad2FHikerAfterBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FSuperNerd1BattleText
        # 	text_far _VictoryRoad2FSuperNerd1BattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FSuperNerd1EndBattleText
        # 	text_far _VictoryRoad2FSuperNerd1EndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FSuperNerd1AfterBattleText
        # 	text_far _VictoryRoad2FSuperNerd1AfterBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FCooltrainerMBattleText
        # 	text_far _VictoryRoad2FCooltrainerMBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FCooltrainerMEndBattleText
        # 	text_far _VictoryRoad2FCooltrainerMEndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FCooltrainerMAfterBattleText
        # 	text_far _VictoryRoad2FCooltrainerMAfterBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FSuperNerd2BattleText
        # 	text_far _VictoryRoad2FSuperNerd2BattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FSuperNerd2EndBattleText
        # 	text_far _VictoryRoad2FSuperNerd2EndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FSuperNerd2AfterBattleText
        # 	text_far _VictoryRoad2FSuperNerd2AfterBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FSuperNerd3BattleText
        # 	text_far _VictoryRoad2FSuperNerd3BattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FSuperNerd3EndBattleText
        # 	text_far _VictoryRoad2FSuperNerd3EndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad2FSuperNerd3AfterBattleText
        # 	text_far _VictoryRoad2FSuperNerd3AfterBattleText

        # 	text_end


