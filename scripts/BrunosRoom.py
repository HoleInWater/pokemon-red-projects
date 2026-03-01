class Z80_scripts_BrunosRoom:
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
        # LABEL: BrunosRoom_Script
        # self.BrunoShowOrHideExitBlock()
        # self.EnableAutoTextBoxDrawing()
        self.HL = BrunosRoomTrainerHeaders
        self.DE = BrunosRoom_ScriptPointers
        self.A = [wBrunosRoomCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wBrunosRoomCurScript], a

        return
        # 

        # LABEL: BrunoShowOrHideExitBlock
        # ; Blocks or clears the exit to the next room.

        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEvent EVENT_BEAT_BRUNOS_ROOM_TRAINER_0

        # Jump to z, .blockExitToNextRoom
        self.A = 0x5
        # Jump to .setExitBlock
        # .blockExitToNextRoom

        self.A = 0x24
        # .setExitBlock

        # 	ld [wNewTileBlockID], a

        # 	lb bc, 0, 2

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: ResetBrunoScript
        self.A = 0  #  SCRIPT_BRUNOSROOM_DEFAULT
        # 	ld [wBrunosRoomCurScript], a

        return
        # 

        # LABEL: BrunosRoom_ScriptPointers
        # 	def_script_pointers

        # 	dw_const BrunosRoomDefaultScript,               SCRIPT_BRUNOSROOM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_BRUNOSROOM_BRUNO_START_BATTLE

        # 	dw_const BrunosRoomBrunoEndBattleScript,        SCRIPT_BRUNOSROOM_BRUNO_END_BATTLE

        # 	dw_const BrunosRoomPlayerIsMovingScript,        SCRIPT_BRUNOSROOM_PLAYER_IS_MOVING

        # 	dw_const BrunosRoomNoopScript,                  SCRIPT_BRUNOSROOM_NOOP

        # 

        # LABEL: BrunosRoomNoopScript
        return
        # 

        # LABEL: BrunoScriptWalkIntoRoom
        # ; Walk six steps upward.

        self.HL = wSimulatedJoypadStatesEnd
        self.A = PAD_UP
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        self.A = 0x6
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_BRUNOSROOM_PLAYER_IS_MOVING
        # 	ld [wBrunosRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: BrunosRoomDefaultScript
        self.HL = BrunoEntranceCoords
        # self.ArePlayerCoordsInArray()
        # Jump to nc, CheckFightingMapTrainers
        self.A = 0
        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyHeld], a

        # 	ld [wSimulatedJoypadStatesEnd], a

        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = [wCoordIndex]
        # Compare A with $3  #  Is player standing one tile above the exit?
        # Jump to c, .stopPlayerFromLeaving
        # 	CheckAndSetEvent EVENT_AUTOWALKED_INTO_BRUNOS_ROOM

        # Jump to z, BrunoScriptWalkIntoRoom
        # .stopPlayerFromLeaving

        self.A = TEXT_BRUNOSROOM_BRUNO_DONT_RUN_AWAY
        # 	ldh [hTextID], a

        # self.DisplayTextID()  #  "Don't run away!"
        self.A = PAD_UP
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_BRUNOSROOM_PLAYER_IS_MOVING
        # 	ld [wBrunosRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: BrunoEntranceCoords
        # 	dbmapcoord  4, 10

        # 	dbmapcoord  5, 10

        # 	dbmapcoord  4, 11

        # 	dbmapcoord  5, 11

        # 	db -1 ; end

        # 

        # LABEL: BrunosRoomPlayerIsMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = 0  #  SCRIPT_BRUNOSROOM_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wBrunosRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: BrunosRoomBrunoEndBattleScript
        # self.EndTrainerBattle()
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, ResetBrunoScript
        self.A = TEXT_BRUNOSROOM_BRUNO
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: BrunosRoom_TextPointers
        # 	def_text_pointers

        # 	dw_const BrunosRoomBrunoText,            TEXT_BRUNOSROOM_BRUNO

        # 	dw_const BrunosRoomBrunoDontRunAwayText, TEXT_BRUNOSROOM_BRUNO_DONT_RUN_AWAY

        # 

        # LABEL: BrunosRoomTrainerHeaders
        # 	def_trainers

        # LABEL: BrunosRoomTrainerHeader0
        # 	trainer EVENT_BEAT_BRUNOS_ROOM_TRAINER_0, 0, BrunoBeforeBattleText, BrunoEndBattleText, BrunoAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: BrunosRoomBrunoText
        # 	text_asm

        self.HL = BrunosRoomTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: BrunoBeforeBattleText
        # 	text_far _BrunoBeforeBattleText

        # 	text_end

        # 

        # LABEL: BrunoEndBattleText
        # 	text_far _BrunoEndBattleText

        # 	text_end

        # 

        # LABEL: BrunoAfterBattleText
        # 	text_far _BrunoAfterBattleText

        # 	text_end

        # 

        # LABEL: BrunosRoomBrunoDontRunAwayText
        # 	text_far _BrunosRoomBrunoDontRunAwayText

        # 	text_end


