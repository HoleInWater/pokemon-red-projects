class Z80_scripts_RocketHideoutB2F:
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
        # LABEL: RocketHideoutB2F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = RocketHideout2TrainerHeaders
        self.DE = RocketHideoutB2F_ScriptPointers
        self.A = [wRocketHideoutB2FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRocketHideoutB2FCurScript], a

        return
        # 

        # LABEL: RocketHideoutB2F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const RocketHideoutB2FDefaultScript,         SCRIPT_ROCKETHIDEOUTB2F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROCKETHIDEOUTB2F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROCKETHIDEOUTB2F_END_BATTLE

        # 	dw_const RocketHideoutB2FPlayerSpinningScript,  SCRIPT_ROCKETHIDEOUTB2F_PLAYER_SPINNING

        # 

        # LABEL: RocketHideoutB2FDefaultScript
        self.A = [wYCoord]
        self.B = self.A
        self.A = [wXCoord]
        self.C = self.A
        self.HL = RocketHideout2ArrowTilePlayerMovement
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

        self.A = SCRIPT_ROCKETHIDEOUTB2F_PLAYER_SPINNING
        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: RocketHideout2ArrowTilePlayerMovement
        # 	map_coord_movement  4,  9, RocketHideout2ArrowMovement1

        # 	map_coord_movement  4, 11, RocketHideout2ArrowMovement2

        # 	map_coord_movement  4, 15, RocketHideout2ArrowMovement3

        # 	map_coord_movement  4, 16, RocketHideout2ArrowMovement4

        # 	map_coord_movement  4, 19, RocketHideout2ArrowMovement1

        # 	map_coord_movement  4, 22, RocketHideout2ArrowMovement5

        # 	map_coord_movement  5, 14, RocketHideout2ArrowMovement6

        # 	map_coord_movement  6, 22, RocketHideout2ArrowMovement7

        # 	map_coord_movement  6, 24, RocketHideout2ArrowMovement8

        # 	map_coord_movement  8,  9, RocketHideout2ArrowMovement9

        # 	map_coord_movement  8, 12, RocketHideout2ArrowMovement10

        # 	map_coord_movement  8, 15, RocketHideout2ArrowMovement8

        # 	map_coord_movement  8, 19, RocketHideout2ArrowMovement9

        # 	map_coord_movement  8, 23, RocketHideout2ArrowMovement11

        # 	map_coord_movement  9, 14, RocketHideout2ArrowMovement12

        # 	map_coord_movement  9, 22, RocketHideout2ArrowMovement12

        # 	map_coord_movement 10,  9, RocketHideout2ArrowMovement13

        # 	map_coord_movement 10, 10, RocketHideout2ArrowMovement14

        # 	map_coord_movement 10, 15, RocketHideout2ArrowMovement15

        # 	map_coord_movement 10, 17, RocketHideout2ArrowMovement16

        # 	map_coord_movement 10, 19, RocketHideout2ArrowMovement17

        # 	map_coord_movement 10, 25, RocketHideout2ArrowMovement2

        # 	map_coord_movement 11, 14, RocketHideout2ArrowMovement18

        # 	map_coord_movement 11, 16, RocketHideout2ArrowMovement19

        # 	map_coord_movement 11, 18, RocketHideout2ArrowMovement12

        # 	map_coord_movement 12,  9, RocketHideout2ArrowMovement20

        # 	map_coord_movement 12, 11, RocketHideout2ArrowMovement21

        # 	map_coord_movement 12, 13, RocketHideout2ArrowMovement22

        # 	map_coord_movement 12, 17, RocketHideout2ArrowMovement23

        # 	map_coord_movement 13, 10, RocketHideout2ArrowMovement24

        # 	map_coord_movement 13, 12, RocketHideout2ArrowMovement25

        # 	map_coord_movement 13, 16, RocketHideout2ArrowMovement26

        # 	map_coord_movement 13, 18, RocketHideout2ArrowMovement27

        # 	map_coord_movement 13, 19, RocketHideout2ArrowMovement28

        # 	map_coord_movement 13, 22, RocketHideout2ArrowMovement29

        # 	map_coord_movement 13, 23, RocketHideout2ArrowMovement30

        # 	map_coord_movement 14, 17, RocketHideout2ArrowMovement31

        # 	map_coord_movement 15, 16, RocketHideout2ArrowMovement12

        # 	map_coord_movement 16, 14, RocketHideout2ArrowMovement32

        # 	map_coord_movement 16, 16, RocketHideout2ArrowMovement33

        # 	map_coord_movement 16, 18, RocketHideout2ArrowMovement34

        # 	map_coord_movement 17, 10, RocketHideout2ArrowMovement35

        # 	map_coord_movement 17, 11, RocketHideout2ArrowMovement36

        # 	db -1 ; end

        # 

        # ;format: direction, count

        # ;each list is read starting from the $FF and working backwards

        # LABEL: RocketHideout2ArrowMovement1
        # 	db PAD_LEFT, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement2
        # 	db PAD_RIGHT, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement3
        # 	db PAD_UP, 4

        # 	db PAD_RIGHT, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement4
        # 	db PAD_UP, 4

        # 	db PAD_RIGHT, 4

        # 	db PAD_UP, 1

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement5
        # 	db PAD_LEFT, 2

        # 	db PAD_UP, 3

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement6
        # 	db PAD_DOWN, 2

        # 	db PAD_RIGHT, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement7
        # 	db PAD_UP, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement8
        # 	db PAD_UP, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement9
        # 	db PAD_LEFT, 6

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement10
        # 	db PAD_UP, 1

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement11
        # 	db PAD_LEFT, 6

        # 	db PAD_UP, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement12
        # 	db PAD_DOWN, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement13
        # 	db PAD_LEFT, 8

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement14
        # 	db PAD_LEFT, 8

        # 	db PAD_UP, 1

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement15
        # 	db PAD_LEFT, 8

        # 	db PAD_UP, 6

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement16
        # 	db PAD_UP, 2

        # 	db PAD_RIGHT, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement17
        # 	db PAD_UP, 2

        # 	db PAD_RIGHT, 4

        # 	db PAD_UP, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement18
        # 	db PAD_DOWN, 2

        # 	db PAD_RIGHT, 4

        # 	db PAD_DOWN, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement19
        # 	db PAD_DOWN, 2

        # 	db PAD_RIGHT, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement20
        # 	db PAD_LEFT, 10

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement21
        # 	db PAD_LEFT, 10

        # 	db PAD_UP, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement22
        # 	db PAD_LEFT, 10

        # 	db PAD_UP, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement23
        # 	db PAD_UP, 2

        # 	db PAD_RIGHT, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement24
        # 	db PAD_RIGHT, 1

        # 	db PAD_DOWN, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement25
        # 	db PAD_RIGHT, 1

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement26
        # 	db PAD_DOWN, 2

        # 	db PAD_RIGHT, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement27
        # 	db PAD_DOWN, 2

        # 	db PAD_LEFT, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement28
        # 	db PAD_UP, 2

        # 	db PAD_RIGHT, 4

        # 	db PAD_UP, 2

        # 	db PAD_LEFT, 3

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement29
        # 	db PAD_DOWN, 2

        # 	db PAD_LEFT, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement30
        # 	db PAD_LEFT, 6

        # 	db PAD_UP, 4

        # 	db PAD_LEFT, 5

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement31
        # 	db PAD_UP, 2

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement32
        # 	db PAD_UP, 1

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement33
        # 	db PAD_UP, 3

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement34
        # 	db PAD_UP, 5

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement35
        # 	db PAD_RIGHT, 1

        # 	db PAD_DOWN, 2

        # 	db PAD_LEFT, 4

        # 	db -1 ; end

        # 

        # LABEL: RocketHideout2ArrowMovement36
        # 	db PAD_LEFT, 10

        # 	db PAD_UP, 2

        # 	db PAD_LEFT, 5

        # 	db -1 ; end

        # 

        # LABEL: RocketHideoutB2FPlayerSpinningScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # Jump to nz, LoadSpinnerArrowTiles
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.HL = wMovementFlags
        # 	res BIT_SPINNING, [hl]

        self.A = SCRIPT_ROCKETHIDEOUTB2F_DEFAULT
        # 	ld [wCurMapScript], a

        return
        # 

        # INCLUDE "engine/overworld/spinners.asm"

        # 

        # LABEL: RocketHideoutB2F_TextPointers
        # 	def_text_pointers

        # 	dw_const RocketHideoutB2FRocketText, TEXT_ROCKETHIDEOUTB2F_ROCKET

        # 	dw_const PickUpItemText,             TEXT_ROCKETHIDEOUTB2F_MOON_STONE

        # 	dw_const PickUpItemText,             TEXT_ROCKETHIDEOUTB2F_NUGGET

        # 	dw_const PickUpItemText,             TEXT_ROCKETHIDEOUTB2F_TM_HORN_DRILL

        # 	dw_const PickUpItemText,             TEXT_ROCKETHIDEOUTB2F_SUPER_POTION

        # 

        # LABEL: RocketHideout2TrainerHeaders
        # 	def_trainers

        # LABEL: RocketHideout2TrainerHeader0
        # 	trainer EVENT_BEAT_ROCKET_HIDEOUT_2_TRAINER_0, 4, RocketHideoutB2FRocketBattleText, RocketHideoutB2FRocketEndBattleText, RocketHideoutB2FRocketAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: RocketHideoutB2FRocketText
        # 	text_asm

        self.HL = RocketHideout2TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RocketHideoutB2FRocketBattleText
        # 	text_far _RocketHideoutB2FRocketBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB2FRocketEndBattleText
        # 	text_far _RocketHideoutB2FRocketEndBattleText

        # 	text_end

        # 

        # LABEL: RocketHideoutB2FRocketAfterBattleText
        # 	text_far _RocketHideoutB2FRocketAfterBattleText

        # 	text_end


