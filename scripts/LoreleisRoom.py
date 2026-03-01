class Z80_scripts_LoreleisRoom:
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
        # LABEL: LoreleisRoom_Script
        # self.LoreleiShowOrHideExitBlock()
        # self.EnableAutoTextBoxDrawing()
        self.HL = LoreleisRoomTrainerHeaders
        self.DE = LoreleisRoom_ScriptPointers
        self.A = [wLoreleisRoomCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wLoreleisRoomCurScript], a

        return
        # 

        # LABEL: LoreleiShowOrHideExitBlock
        # ; Blocks or clears the exit to the next room.

        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = wElite4Flags
        # 	set BIT_STARTED_ELITE_4, [hl]

        # 	CheckEvent EVENT_BEAT_LORELEIS_ROOM_TRAINER_0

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

        # LABEL: ResetLoreleiScript
        self.A = 0  #  SCRIPT_LORELEISROOM_DEFAULT
        # 	ld [wLoreleisRoomCurScript], a

        return
        # 

        # LABEL: LoreleisRoom_ScriptPointers
        # 	def_script_pointers

        # 	dw_const LoreleisRoomDefaultScript,             SCRIPT_LORELEISROOM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_LORELEISROOM_LORELEI_START_BATTLE

        # 	dw_const LoreleisRoomLoreleiEndBattleScript,    SCRIPT_LORELEISROOM_LORELEI_END_BATTLE

        # 	dw_const LoreleisRoomPlayerIsMovingScript,      SCRIPT_LORELEISROOM_PLAYER_IS_MOVING

        # 	dw_const LoreleisRoomNoopScript,                SCRIPT_LORELEISROOM_NOOP

        # 

        # LABEL: LoreleisRoomNoopScript
        return
        # 

        # LABEL: LoreleiScriptWalkIntoRoom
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
        self.A = SCRIPT_LORELEISROOM_PLAYER_IS_MOVING
        # 	ld [wLoreleisRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: LoreleisRoomDefaultScript
        self.HL = LoreleiEntranceCoords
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
        # 	CheckAndSetEvent EVENT_AUTOWALKED_INTO_LORELEIS_ROOM

        # Jump to z, LoreleiScriptWalkIntoRoom
        # .stopPlayerFromLeaving

        self.A = TEXT_LORELEISROOM_DONT_RUN_AWAY
        # 	ldh [hTextID], a

        # self.DisplayTextID()  #  "Don't run away!"
        self.A = PAD_UP
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_LORELEISROOM_PLAYER_IS_MOVING
        # 	ld [wLoreleisRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: LoreleiEntranceCoords
        # 	dbmapcoord  4, 10

        # 	dbmapcoord  5, 10

        # 	dbmapcoord  4, 11

        # 	dbmapcoord  5, 11

        # 	db -1 ; end

        # 

        # LABEL: LoreleisRoomPlayerIsMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wLoreleisRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: LoreleisRoomLoreleiEndBattleScript
        # self.EndTrainerBattle()
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, ResetLoreleiScript
        self.A = TEXT_LORELEISROOM_LORELEI
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: LoreleisRoom_TextPointers
        # 	def_text_pointers

        # 	dw_const LoreleisRoomLoreleiText,            TEXT_LORELEISROOM_LORELEI

        # 	dw_const LoreleisRoomLoreleiDontRunAwayText, TEXT_LORELEISROOM_DONT_RUN_AWAY

        # 

        # LABEL: LoreleisRoomTrainerHeaders
        # 	def_trainers

        # LABEL: LoreleisRoomTrainerHeader0
        # 	trainer EVENT_BEAT_LORELEIS_ROOM_TRAINER_0, 0, LoreleisRoomLoreleiBeforeBattleText, LoreleisRoomLoreleiEndBattleText, LoreleisRoomLoreleiAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: LoreleisRoomLoreleiText
        # 	text_asm

        self.HL = LoreleisRoomTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: LoreleisRoomLoreleiBeforeBattleText
        # 	text_far _LoreleisRoomLoreleiBeforeBattleText

        # 	text_end

        # 

        # LABEL: LoreleisRoomLoreleiEndBattleText
        # 	text_far _LoreleisRoomLoreleiEndBattleText

        # 	text_end

        # 

        # LABEL: LoreleisRoomLoreleiAfterBattleText
        # 	text_far _LoreleisRoomLoreleiAfterBattleText

        # 	text_end

        # 

        # LABEL: LoreleisRoomLoreleiDontRunAwayText
        # 	text_far _LoreleisRoomLoreleiDontRunAwayText

        # 	text_end


