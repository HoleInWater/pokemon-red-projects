class Z80_scripts_PokemonTower7F:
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
        # LABEL: PokemonTower7F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = PokemonTower7TrainerHeaders
        self.DE = PokemonTower7F_ScriptPointers
        self.A = [wPokemonTower7FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPokemonTower7FCurScript], a

        return
        # 

        # LABEL: PokemonTower7FSetDefaultScript
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wPokemonTower7FCurScript], a ; SCRIPT_POKEMONTOWER7F_DEFAULT

        # 	ld [wCurMapScript], a ; SCRIPT_POKEMONTOWER7F_DEFAULT

        return
        # 

        # LABEL: PokemonTower7F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_POKEMONTOWER7F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_POKEMONTOWER7F_START_BATTLE

        # 	dw_const PokemonTower7FEndBattleScript,         SCRIPT_POKEMONTOWER7F_END_BATTLE

        # 	dw_const PokemonTower7FHideNPCScript,           SCRIPT_POKEMONTOWER7F_HIDE_NPC

        # 	dw_const PokemonTower7FWarpToMrFujiHouseScript, SCRIPT_POKEMONTOWER7F_WARP_TO_MR_FUJI_HOUSE

        # 

        # LABEL: PokemonTower7FEndBattleScript
        self.HL = wMiscFlags
        # 	res BIT_SEEN_BY_TRAINER, [hl]

        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, PokemonTower7FSetDefaultScript
        # self.EndTrainerBattle()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = [wSpriteIndex]
        # 	ldh [hSpriteIndex], a

        # self.DisplayTextID()
        # self.PokemonTower7FRocketLeaveMovementScript()
        self.A = SCRIPT_POKEMONTOWER7F_HIDE_NPC
        # 	ld [wPokemonTower7FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: PokemonTower7FHideNPCScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.HL = wMissableObjectList
        self.A = [wSpriteIndex]
        self.B = self.A
        # .missableObjectsListLoop

        self.A = [hli]
        # Compare A with b  #  search for sprite ID in missing objects list
        self.A = [hli]
        # Jump to nz, .missableObjectsListLoop
        # 	ld [wMissableObjectIndex], a   ; remove missable object

        # 	predef HideObject

        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wSpriteIndex], a

        # 	ld [wTrainerHeaderFlagBit], a

        # 	ld [wOpponentAfterWrongAnswer], a ; not used here; likely a mistake copied from maps/CinnabarGym.asm

        self.A = SCRIPT_POKEMONTOWER7F_DEFAULT
        # 	ld [wPokemonTower7FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: PokemonTower7FWarpToMrFujiHouseScript
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = HS_POKEMON_TOWER_7F_MR_FUJI
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = SPRITE_FACING_UP
        # 	ld [wSpritePlayerStateData1FacingDirection], a

        self.A = MR_FUJIS_HOUSE
        # 	ldh [hWarpDestinationMap], a

        self.A = 0x1
        # 	ld [wDestinationWarpID], a

        self.A = LAVENDER_TOWN
        # 	ld [wLastMap], a

        self.HL = wStatusFlags3
        # 	set BIT_WARP_FROM_CUR_SCRIPT, [hl]

        self.A = SCRIPT_POKEMONTOWER7F_DEFAULT
        # 	ld [wPokemonTower7FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: PokemonTower7FRocketLeaveMovementScript
        self.HL = PokemonTower7FNPCCoordMovementTable
        self.A = [wSpriteIndex]
        self.A = (self.A - 1) & 0xFF
        # 	swap a

        self.D = 0x0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [wYCoord]
        self.B = self.A
        self.A = [wXCoord]
        self.C = self.A
        # .loop

        self.A = [hli]
        # Compare A with b
        # Jump to nz, .inc_and_skip
        self.A = [hli]
        # Compare A with c
        # Jump to nz, .skip
        self.A = [hli]
        self.D = [hl]
        self.E = self.A
        self.A = [wSpriteIndex]
        # 	ldh [hSpriteIndex], a

        # Jump to MoveSprite
        # .inc_and_skip

        self.HL = (self.HL + 1) & 0xFF
        # .skip

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # 

        # LABEL: PokemonTower7FNPCCoordMovementTable
        # 	map_coord_movement  9, 12, PokemonTower7FRocket1ExitRightDownMovement

        # 	map_coord_movement 10, 11, PokemonTower7FRocket1ExitDownRightMovement

        # 	map_coord_movement 11, 11, PokemonTower7FRocketExitDownMovement

        # 	map_coord_movement 12, 11, PokemonTower7FRocketExitDownMovement

        # 	map_coord_movement 12, 10, PokemonTower7FRocket2ExitLeftDownMovement

        # 	map_coord_movement 11,  9, PokemonTower7FRocket2ExitDownLeftMovement

        # 	map_coord_movement 10,  9, PokemonTower7FRocketExitDownMovement

        # 	map_coord_movement  9,  9, PokemonTower7FRocketExitDownMovement

        # 	map_coord_movement  9,  8, PokemonTower7FRocket3ExitRightDownMovement

        # 	map_coord_movement 10,  7, PokemonTower7FRocketExitDownMovement

        # 	map_coord_movement 11,  7, PokemonTower7FRocketExitDownMovement

        # 	map_coord_movement 12,  7, PokemonTower7FRocketExitDownMovement

        # 

        # LABEL: PokemonTower7FRocket1ExitRightDownMovement
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_LEFT

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower7FRocket1ExitDownRightMovement
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower7FRocketExitDownMovement
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower7FRocket2ExitLeftDownMovement
        # 	db NPC_MOVEMENT_LEFT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower7FRocket2ExitDownLeftMovement
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_LEFT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower7FRocket3ExitRightDownMovement
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower7F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonTower7FRocket1Text, TEXT_POKEMONTOWER7F_ROCKET1

        # 	dw_const PokemonTower7FRocket2Text, TEXT_POKEMONTOWER7F_ROCKET2

        # 	dw_const PokemonTower7FRocket3Text, TEXT_POKEMONTOWER7F_ROCKET3

        # 	dw_const PokemonTower7FMrFujiText,  TEXT_POKEMONTOWER7F_MR_FUJI

        # 

        # LABEL: PokemonTower7TrainerHeaders
        # 	def_trainers

        # LABEL: PokemonTower7TrainerHeader0
        # 	trainer EVENT_BEAT_POKEMONTOWER_7_TRAINER_0, 3, PokemonTower7FRocket1BattleText, PokemonTower7FRocket1EndBattleText, PokemonTower7FRocket1AfterBattleText

        # LABEL: PokemonTower7TrainerHeader1
        # 	trainer EVENT_BEAT_POKEMONTOWER_7_TRAINER_1, 3, PokemonTower7FRocket2BattleText, PokemonTower7FRocket2EndBattleText, PokemonTower7FRocket2AfterBattleText

        # LABEL: PokemonTower7TrainerHeader2
        # 	trainer EVENT_BEAT_POKEMONTOWER_7_TRAINER_2, 3, PokemonTower7FRocket3BattleText, PokemonTower7FRocket3EndBattleText, PokemonTower7FRocket3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower7FRocket1Text
        # 	text_asm

        self.HL = PokemonTower7TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower7FRocket2Text
        # 	text_asm

        self.HL = PokemonTower7TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower7FRocket3Text
        # 	text_asm

        self.HL = PokemonTower7TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower7FMrFujiText
        # 	text_asm

        self.HL = .RescueText
        # self.PrintText()
        # 	SetEvent EVENT_RESCUED_MR_FUJI

        # 	SetEvent EVENT_RESCUED_MR_FUJI_2

        self.A = HS_MR_FUJIS_HOUSE_MR_FUJI
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = HS_SAFFRON_CITY_E
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_SAFFRON_CITY_F
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = SCRIPT_POKEMONTOWER7F_WARP_TO_MR_FUJI_HOUSE
        # 	ld [wPokemonTower7FCurScript], a

        # 	ld [wCurMapScript], a

        # Jump to TextScriptEnd
        # 

        # LABEL: .RescueText
        # 	text_far _PokemonTower7FMrFujiRescueText

        # 	text_end

        # 

        # LABEL: PokemonTower7FRocket1BattleText
        # 	text_far _PokemonTower7FRocket1BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower7FRocket1EndBattleText
        # 	text_far _PokemonTower7FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower7FRocket1AfterBattleText
        # 	text_far _PokemonTower7FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower7FRocket2BattleText
        # 	text_far _PokemonTower7FRocket2BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower7FRocket2EndBattleText
        # 	text_far _PokemonTower7FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower7FRocket2AfterBattleText
        # 	text_far _PokemonTower7FRocket2AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower7FRocket3BattleText
        # 	text_far _PokemonTower7FRocket3BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower7FRocket3EndBattleText
        # 	text_far _PokemonTower7FRocket3EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower7FRocket3AfterBattleText
        # 	text_far _PokemonTower7FRocket3AfterBattleText

        # 	text_end


