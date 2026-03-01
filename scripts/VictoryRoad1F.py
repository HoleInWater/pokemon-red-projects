class Z80_scripts_VictoryRoad1F:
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
        # LABEL: VictoryRoad1F_Script
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # self.nz, .next()
        # self.EnableAutoTextBoxDrawing()
        self.HL = VictoryRoad1TrainerHeaders
        self.DE = VictoryRoad1F_ScriptPointers
        self.A = [wVictoryRoad1FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wVictoryRoad1FCurScript], a

        return
        # .next

        # 	CheckEvent EVENT_VICTORY_ROAD_1_BOULDER_ON_SWITCH

        # 	ret z

        self.A = 0x1d
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 6, 4

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: VictoryRoad1F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const VictoryRoad1FDefaultScript,            SCRIPT_VICTORYROAD1F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_VICTORYROAD1F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_VICTORYROAD1F_END_BATTLE

        # 

        # LABEL: VictoryRoad1FDefaultScript
        # 	CheckEvent EVENT_VICTORY_ROAD_1_BOULDER_ON_SWITCH

        # Jump to nz, CheckFightingMapTrainers
        self.HL = .SwitchCoords
        # self.CheckBoulderCoords()
        # Jump to nc, CheckFightingMapTrainers
        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        # 	SetEvent EVENT_VICTORY_ROAD_1_BOULDER_ON_SWITCH

        return
        # 

        # LABEL: .SwitchCoords
        # 	dbmapcoord 17, 13

        # 	db -1 ; end

        # 

        # LABEL: VictoryRoad1F_TextPointers
        # 	def_text_pointers

        # 	dw_const VictoryRoad1FCooltrainerFText, TEXT_VICTORYROAD1F_COOLTRAINER_F

        # 	dw_const VictoryRoad1FCooltrainerMText, TEXT_VICTORYROAD1F_COOLTRAINER_M

        # 	dw_const PickUpItemText,                TEXT_VICTORYROAD1F_TM_SKY_ATTACK

        # 	dw_const PickUpItemText,                TEXT_VICTORYROAD1F_RARE_CANDY

        # 	dw_const BoulderText,                   TEXT_VICTORYROAD1F_BOULDER1

        # 	dw_const BoulderText,                   TEXT_VICTORYROAD1F_BOULDER2

        # 	dw_const BoulderText,                   TEXT_VICTORYROAD1F_BOULDER3

        # 

        # LABEL: VictoryRoad1TrainerHeaders
        # 	def_trainers

        # LABEL: VictoryRoad1TrainerHeader0
        # 	trainer EVENT_BEAT_VICTORY_ROAD_1_TRAINER_0, 2, VictoryRoad1FCooltrainerFBattleText, VictoryRoad1FCooltrainerFEndBattleText, VictoryRoad1FCooltrainerFAfterBattleText

        # LABEL: VictoryRoad1TrainerHeader1
        # 	trainer EVENT_BEAT_VICTORY_ROAD_1_TRAINER_1, 2, VictoryRoad1FCooltrainerMBattleText, VictoryRoad1FCooltrainerMEndBattleText, VictoryRoad1FCooltrainerMAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: VictoryRoad1FCooltrainerFText
        # 	text_asm

        self.HL = VictoryRoad1TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad1FCooltrainerMText
        # 	text_asm

        self.HL = VictoryRoad1TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: VictoryRoad1FCooltrainerFBattleText
        # 	text_far _VictoryRoad1FCooltrainerFBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad1FCooltrainerFEndBattleText
        # 	text_far _VictoryRoad1FCooltrainerFEndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad1FCooltrainerFAfterBattleText
        # 	text_far _VictoryRoad1FCooltrainerFAfterBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad1FCooltrainerMBattleText
        # 	text_far _VictoryRoad1FCooltrainerMBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad1FCooltrainerMEndBattleText
        # 	text_far _VictoryRoad1FCooltrainerMEndBattleText

        # 	text_end

        # 

        # LABEL: VictoryRoad1FCooltrainerMAfterBattleText
        # 	text_far _VictoryRoad1FCooltrainerMAfterBattleText

        # 	text_end


