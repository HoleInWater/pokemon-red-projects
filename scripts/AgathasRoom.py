class Z80_scripts_AgathasRoom:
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
        # LABEL: AgathasRoom_Script
        # self.AgathaShowOrHideExitBlock()
        # self.EnableAutoTextBoxDrawing()
        self.HL = AgathasRoomTrainerHeaders
        self.DE = AgathasRoom_ScriptPointers
        self.A = [wAgathasRoomCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wAgathasRoomCurScript], a

        return
        # 

        # LABEL: AgathaShowOrHideExitBlock
        # ; Blocks or clears the exit to the next room.

        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEvent EVENT_BEAT_AGATHAS_ROOM_TRAINER_0

        # Jump to z, .blockExitToNextRoom
        self.A = 0xe
        # Jump to .setExitBlock
        # .blockExitToNextRoom

        self.A = 0x3b
        # .setExitBlock

        # 	ld [wNewTileBlockID], a

        # 	lb bc, 0, 2

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: ResetAgathaScript
        self.A = 0  #  SCRIPT_AGATHASROOM_DEFAULT
        # 	ld [wAgathasRoomCurScript], a

        return
        # 

        # LABEL: AgathasRoom_ScriptPointers
        # 	def_script_pointers

        # 	dw_const AgathasRoomDefaultScript,              SCRIPT_AGATHASROOM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_AGATHASROOM_AGATHA_START_BATTLE

        # 	dw_const AgathasRoomAgathaEndBattleScript,      SCRIPT_AGATHASROOM_AGATHA_END_BATTLE

        # 	dw_const AgathasRoomPlayerIsMovingScript,       SCRIPT_AGATHASROOM_PLAYER_IS_MOVING

        # 	dw_const AgathasRoomNoopScript,                 SCRIPT_AGATHASROOM_NOOP

        # 

        # LABEL: AgathasRoomNoopScript
        return
        # 

        # LABEL: AgathaScriptWalkIntoRoom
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
        self.A = SCRIPT_AGATHASROOM_PLAYER_IS_MOVING
        # 	ld [wAgathasRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: AgathasRoomDefaultScript
        self.HL = AgathaEntranceCoords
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
        # 	CheckAndSetEvent EVENT_AUTOWALKED_INTO_AGATHAS_ROOM

        # Jump to z, AgathaScriptWalkIntoRoom
        # .stopPlayerFromLeaving

        self.A = TEXT_AGATHASROOM_AGATHA_DONT_RUN_AWAY
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = PAD_UP
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_AGATHASROOM_PLAYER_IS_MOVING
        # 	ld [wAgathasRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: AgathaEntranceCoords
        # 	dbmapcoord  4, 10

        # 	dbmapcoord  5, 10

        # 	dbmapcoord  4, 11

        # 	dbmapcoord  5, 11

        # 	db -1 ; end

        # 

        # LABEL: AgathasRoomPlayerIsMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wAgathasRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: AgathasRoomAgathaEndBattleScript
        # self.EndTrainerBattle()
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, ResetAgathaScript
        self.A = TEXT_AGATHASROOM_AGATHA
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SCRIPT_CHAMPIONSROOM_PLAYER_ENTERS
        # 	ld [wChampionsRoomCurScript], a

        return
        # 

        # LABEL: AgathasRoom_TextPointers
        # 	def_text_pointers

        # 	dw_const AgathasRoomAgathaText,            TEXT_AGATHASROOM_AGATHA

        # 	dw_const AgathasRoomAgathaDontRunAwayText, TEXT_AGATHASROOM_AGATHA_DONT_RUN_AWAY

        # 

        # LABEL: AgathasRoomTrainerHeaders
        # 	def_trainers

        # LABEL: AgathasRoomTrainerHeader0
        # 	trainer EVENT_BEAT_AGATHAS_ROOM_TRAINER_0, 0, AgathaBeforeBattleText, AgathaEndBattleText, AgathaAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: AgathasRoomAgathaText
        # 	text_asm

        self.HL = AgathasRoomTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: AgathaBeforeBattleText
        # 	text_far _AgathaBeforeBattleText

        # 	text_end

        # 

        # LABEL: AgathaEndBattleText
        # 	text_far _AgathaEndBattleText

        # 	text_end

        # 

        # LABEL: AgathaAfterBattleText
        # 	text_far _AgathaAfterBattleText

        # 	text_end

        # 

        # LABEL: AgathasRoomAgathaDontRunAwayText
        # 	text_far _AgathasRoomAgathaDontRunAwayText

        # 	text_end


