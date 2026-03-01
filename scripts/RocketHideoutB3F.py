class Z80_scripts_RocketHideoutB3F:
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
        # LABEL: RocketHideoutB3F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = RocketHideout3TrainerHeaders
        self.DE = RocketHideoutB3F_ScriptPointers
        self.A = [wRocketHideoutB3FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRocketHideoutB3FCurScript], a

        return
        # 

        # LABEL: RocketHideoutB3F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const RocketHideoutB3FDefaultScript,         SCRIPT_ROCKETHIDEOUTB3F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROCKETHIDEOUTB3F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROCKETHIDEOUTB3F_END_BATTLE

        # 	dw_const RocketHideoutB3FPlayerSpinningScript,  SCRIPT_ROCKETHIDEOUTB3F_PLAYER_SPINNING

        # 

        # LABEL: RocketHideoutB3FDefaultScript
        self.A = [wYCoord]
        self.B = self.A
        self.A = [wXCoord]
        self.C = self.A
        self.HL = RocketHideout3ArrowTilePlayerMovement
        # self.DecodeArrowMovementRLE()
        # Compare A with $ff
        # Jump to z, CheckFightingMapTrainers
        self.HL = wMovementFlags
        # 	set BIT_SPINNING, [hl]

        # self.StartSimulatingJoypadStates()
        self.A = SFX_ARROW_TILES
        # self.PlaySound()
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_ROCKETHIDEOUTB3F_PLAYER_SPINNING
        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: RocketHideout3ArrowTilePlayerMovement
        # 	map_coord_movement 10, 13, RocketHideout3ArrowMovement6

        # 	map_coord_movement 10, 19, RocketHideout3ArrowMovement1

        # 	map_coord_movement 11, 18, RocketHideout3ArrowMovement2

        # 	map_coord_movement 12, 11, RocketHideout3ArrowMovement3

        # 	map_coord_movement 12, 17, RocketHideout3ArrowMovement4

        # 	map_coord_movement 12, 20, RocketHideout3ArrowMovement5

        # 	map_coord_movement 13, 16, RocketHideout3ArrowMovement6

        # 	map_coord_movement 14, 11, RocketHideout3ArrowMovement7

        # 	map_coord_movement 14, 15, RocketHideout3ArrowMovement6

        # 	map_coord_movement 14, 17, RocketHideout3ArrowMovement8

        # 	map_coord_movement 14, 19, RocketHideout3ArrowMovement9

        # 	map_coord_movement 15, 16, RocketHideout3ArrowMovement7

        # 	map_coord_movement 15, 18, RocketHideout3ArrowMovement10

        # 	map_coord_movement 16, 13, RocketHideout3ArrowMovement11

        # 	map_coord_movement 17, 12, RocketHideout3ArrowMovement10

        # 	map_coord_movement 18, 16, RocketHideout3ArrowMovement12

        # 	db -1 ; end

        # 

        # ;format: direction, count

        # ;each list is read starting from the $FF and working backwards

        # LABEL: RocketHideout3ArrowMovement1
        # 	db PAD_RIGHT, 4

        # 	db PAD_UP, 4

        # 	db PAD_RIGHT, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement2
        # 	db PAD_DOWN, 4

        # 	db PAD_RIGHT, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement3
        # 	db PAD_LEFT, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement4
        # 	db PAD_RIGHT, 4

        # 	db PAD_UP, 2

        # 	db PAD_RIGHT, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement5
        # 	db PAD_RIGHT, 4

        # 	db PAD_UP, 2

        # 	db PAD_RIGHT, 2

        # 	db PAD_UP, 3

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement6
        # 	db PAD_RIGHT, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement7
        # 	db PAD_RIGHT, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement8
        # 	db PAD_RIGHT, 4

        # 	db PAD_UP, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement9
        # 	db PAD_RIGHT, 4

        # 	db PAD_UP, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement10
        # 	db PAD_DOWN, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement11
        # 	db PAD_UP, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout3ArrowMovement12
        # 	db PAD_UP, 1

        # 	db -1 ; end

        # 

        # LABEL: RocketHideoutB3FPlayerSpinningScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # Jump to nz, LoadSpinnerArrowTiles
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.HL = wMovementFlags
        # 	res BIT_SPINNING, [hl]

        self.A = SCRIPT_ROCKETHIDEOUTB3F_DEFAULT
        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: RocketHideoutB3F_TextPointers
        # 	def_text_pointers

        # 	dw_const RocketHideoutB3FRocket1Text, TEXT_ROCKETHIDEOUTB3F_ROCKET1

        # 	dw_const RocketHideoutB3FRocket2Text, TEXT_ROCKETHIDEOUTB3F_ROCKET2

        # 	dw_const PickUpItemText,              TEXT_ROCKETHIDEOUTB3F_TM_DOUBLE_EDGE

        # 	dw_const PickUpItemText,              TEXT_ROCKETHIDEOUTB3F_RARE_CANDY

        # 

        # LABEL: RocketHideout3TrainerHeaders
        # 	def_trainers

        # LABEL: RocketHideout3TrainerHeader0
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_3_TRAINER_0, 2, RocketHideoutB3FRocket1BattleText, RocketHideoutB3FRocket1EndBattleText, RocketHideoutB3FRocket1AfterBattleText

        # LABEL: RocketHideout3TrainerHeader1
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_3_TRAINER_1, 4, RocketHideoutB3FRocket2BattleText, RocketHideoutB3FRocket2EndBattleText, RocketHideoutB3FRocket2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: RocketHideoutB3FRocket1Text
        # 	text_asm

        self.HL = RocketHideout3TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB3FRocket1BattleText
        # 	text_far _RocketHideoutB3FRocket1BattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB3FRocket1EndBattleText
        # 	text_far _RocketHideoutB3FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB3FRocket1AfterBattleText
        # 	text_far _RocketHideoutB3FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB3FRocket2Text
        # 	text_asm

        self.HL = RocketHideout3TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB3FRocket2BattleText
        # 	text_far _RocketHideout3BattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB3FRocket2EndBattleText
        # 	text_far _RocketHideout3EndBattleText3

        # 	text_end

        # 

        # LABEL: RocketHideoutB3FRocket2AfterBattleText
        # 	text_far _RocketHide3AfterBattleText3

        # 	text_end


