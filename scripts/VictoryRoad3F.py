class Z80_scripts_VictoryRoad3F:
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
        # LABEL: VictoryRoad3F_Script
        # self.VictoryRoad3FCheckBoulderEventScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = VictoryRoad3TrainerHeaders
        self.DE = VictoryRoad3F_ScriptPointers
        self.A = [wVictoryRoad3FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wVictoryRoad3FCurScript], a

        return
        # 

        # LABEL: VictoryRoad3FCheckBoulderEventScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEventHL EVENT_VICTORY_ROAD_3_BOULDER_ON_SWITCH1

        # 	ret z

        self.A = 0x1d
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 5, 3

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: VictoryRoad3F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const VictoryRoad3FDefaultScript,            SCRIPT_VICTORYROAD3F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_VICTORYROAD3F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_VICTORYROAD3F_END_BATTLE

        # 

        # LABEL: VictoryRoad3FDefaultScript
        self.HL = wMiscFlags
        # 	bit BIT_PUSHED_BOULDER, [hl]

        # 	res BIT_PUSHED_BOULDER, [hl]

        # Jump to z, .check_switch_hole
        self.HL = .SwitchOrHoleCoords
        # self.CheckBoulderCoords()
        # Jump to nc, .check_switch_hole
        self.A = [wCoordIndex]
        # Compare A with $1
        # Jump to nz, .handle_hole
        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        # 	SetEvent EVENT_VICTORY_ROAD_3_BOULDER_ON_SWITCH1

        return
        # .handle_hole

        # 	CheckAndSetEvent EVENT_VICTORY_ROAD_3_BOULDER_ON_SWITCH2

        # Jump to nz, .check_switch_hole
        self.A = HS_VICTORY_ROAD_3F_BOULDER
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_VICTORY_ROAD_2F_BOULDER
        # 	ld [wMissableObjectIndex], a

        # 	predef_jump ShowObject

        # 

        # LABEL: .SwitchOrHoleCoords
        # 	dbmapcoord  3,  5 ; switch

        # 	dbmapcoord 23, 15 ; hole

        # 	db -1 ; end

        # 

        # .check_switch_hole

        self.A = VICTORY_ROAD_2F
        # 	ld [wDungeonWarpDestinationMap], a

        self.HL = .SwitchOrHoleCoords
        # self.IsPlayerOnDungeonWarp()
        self.A = [wCoordIndex]
        # Compare A with $1
        # Jump to nz, .hole
        self.HL = wStatusFlags3
        # 	res BIT_ON_DUNGEON_WARP, [hl]

        self.HL = wStatusFlags6
        # 	res BIT_DUNGEON_WARP, [hl]

        return
        # .hole

        self.A = [wStatusFlags3]
        # 	bit BIT_ON_DUNGEON_WARP, a

        # Jump to z, CheckFightingMapTrainers
        return
        # 

        # LABEL: VictoryRoad3F_TextPointers
        # 	def_text_pointers

        # 	dw_const VictoryRoad3FCooltrainerM1Text, TEXT_VICTORYROAD3F_COOLTRAINER_M1

        # 	dw_const VictoryRoad3FCooltrainerF1Text, TEXT_VICTORYROAD3F_COOLTRAINER_F1

        # 	dw_const VictoryRoad3FCooltrainerM2Text, TEXT_VICTORYROAD3F_COOLTRAINER_M2

        # 	dw_const VictoryRoad3FCooltrainerF2Text, TEXT_VICTORYROAD3F_COOLTRAINER_F2

        # 	dw_const PickUpItemText,                 TEXT_VICTORYROAD3F_MAX_REVIVE

        # 	dw_const PickUpItemText,                 TEXT_VICTORYROAD3F_TM_EXPLOSION

        # 	dw_const BoulderText,                    TEXT_VICTORYROAD3F_BOULDER1

        # 	dw_const BoulderText,                    TEXT_VICTORYROAD3F_BOULDER2

        # 	dw_const BoulderText,                    TEXT_VICTORYROAD3F_BOULDER3

        # 	dw_const BoulderText,                    TEXT_VICTORYROAD3F_BOULDER4

        # 

        # LABEL: VictoryRoad3TrainerHeaders
        # 	def_trainers

        # LABEL: VictoryRoad3TrainerHeader0
        # 	trainer EVENT_BEAT_VICTORY_ROAD_3_TRAINER_0, 1, VictoryRoad3FCooltrainerM1BattleText, VictoryRoad3FCooltrainerM1EndBattleText, VictoryRoad3FCooltrainerM1AfterBattleText

        # LABEL: VictoryRoad3TrainerHeader1
        # 	trainer EVENT_BEAT_VICTORY_ROAD_3_TRAINER_1, 4, VictoryRoad3FCooltrainerF1BattleText, VictoryRoad3FCooltrainerF1EndBattleText, VictoryRoad3FCooltrainerF1AfterBattleText

        # LABEL: VictoryRoad3TrainerHeader2
        # 	trainer EVENT_BEAT_VICTORY_ROAD_3_TRAINER_2, 4, VictoryRoad3FCooltrainerM2BattleText, VictoryRoad3FCooltrainerM2EndBattleText, VictoryRoad3FCooltrainerM2AfterBattleText

        # LABEL: VictoryRoad3TrainerHeader3
        # 	trainer EVENT_BEAT_VICTORY_ROAD_3_TRAINER_3, 4, VictoryRoad3FCooltrainerF2BattleText, VictoryRoad3FCooltrainerF2EndBattleText, VictoryRoad3FCooltrainerF2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: VictoryRoad3FCooltrainerM1Text
        # 	text_asm

        self.HL = VictoryRoad3TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad3FCooltrainerF1Text
        # 	text_asm

        self.HL = VictoryRoad3TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad3FCooltrainerM2Text
        # 	text_asm

        self.HL = VictoryRoad3TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad3FCooltrainerF2Text
        # 	text_asm

        self.HL = VictoryRoad3TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad3FCooltrainerM1BattleText
        # 	text_far _VictoryRoad3FCooltrainerM1BattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerM1EndBattleText
        # 	text_far _VictoryRoad3FCooltrainerM1EndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerM1AfterBattleText
        # 	text_far _VictoryRoad3FCooltrainerM1AfterBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerF1BattleText
        # 	text_far _VictoryRoad3FCooltrainerF1BattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerF1EndBattleText
        # 	text_far _VictoryRoad3FCooltrainerF1EndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerF1AfterBattleText
        # 	text_far _VictoryRoad3FCooltrainerF1AfterBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerM2BattleText
        # 	text_far _VictoryRoad3FCooltrainerM2BattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerM2EndBattleText
        # 	text_far _VictoryRoad3FCooltrainerM2EndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerM2AfterBattleText
        # 	text_far _VictoryRoad3FCooltrainerM2AfterBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerF2BattleText
        # 	text_far _VictoryRoad3FCooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerF2EndBattleText
        # 	text_far _VictoryRoad3FCooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad3FCooltrainerF2AfterBattleText
        # 	text_far _VictoryRoad3FCooltrainerF2AfterBattleText

        # 	text_end


