class Z80_scripts_LancesRoom:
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
        # LABEL: LancesRoom_Script
        # self.LanceShowOrHideEntranceBlocks()
        # self.EnableAutoTextBoxDrawing()
        self.HL = LancesRoomTrainerHeaders
        self.DE = LancesRoom_ScriptPointers
        self.A = [wLancesRoomCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wLancesRoomCurScript], a

        return
        # 

        # LABEL: LanceShowOrHideEntranceBlocks
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEvent EVENT_LANCES_ROOM_LOCK_DOOR

        # Jump to nz, .closeEntrance
        # 	; open entrance

        self.A = 0x31
        self.B = 0x32
        # Jump to .setEntranceBlocks
        # .closeEntrance

        self.A = 0x72
        self.B = 0x73
        # .setEntranceBlocks

        # ; Replaces the tile blocks so the player can't leave.

        # Stack operation: push bc
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 6, 2

        # self..SetEntranceBlock()
        # Stack operation: pop bc
        self.A = self.B
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 6, 3

        # LABEL: .SetEntranceBlock
        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: ResetLanceScript
        self.A = 0  #  SCRIPT_LANCESROOM_DEFAULT
        # 	ld [wLancesRoomCurScript], a

        return
        # 

        # LABEL: LancesRoom_ScriptPointers
        # 	def_script_pointers

        # 	dw_const LancesRoomDefaultScript,               SCRIPT_LANCESROOM_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_LANCESROOM_LANCE_START_BATTLE

        # 	dw_const LancesRoomLanceEndBattleScript,        SCRIPT_LANCESROOM_LANCE_END_BATTLE

        # 	dw_const LancesRoomPlayerIsMovingScript,        SCRIPT_LANCESROOM_PLAYER_IS_MOVING

        # 	dw_const LancesRoomNoopScript,                  SCRIPT_LANCESROOM_NOOP

        # 

        # LABEL: LancesRoomNoopScript
        return
        # 

        # LABEL: LancesRoomDefaultScript
        # 	CheckEvent EVENT_BEAT_LANCE

        # 	ret nz

        self.HL = LanceTriggerMovementCoords
        # self.ArePlayerCoordsInArray()
        # Jump to nc, CheckFightingMapTrainers
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = [wCoordIndex]
        # Compare A with $3  #  Is player standing next to Lance's sprite?
        # Jump to nc, .notStandingNextToLance
        self.A = TEXT_LANCESROOM_LANCE
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # .notStandingNextToLance

        # Compare A with $5  #  Is player standing on the entrance staircase?
        # Jump to z, WalkToLance
        # 	CheckAndSetEvent EVENT_LANCES_ROOM_LOCK_DOOR

        # 	ret nz

        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        self.A = SFX_GO_INSIDE
        # self.PlaySound()
        # Jump to LanceShowOrHideEntranceBlocks
        # 

        # LABEL: LanceTriggerMovementCoords
        # 	dbmapcoord  5,  1

        # 	dbmapcoord  6,  2

        # 	dbmapcoord  5, 11

        # 	dbmapcoord  6, 11

        # 	dbmapcoord 24, 16

        # 	db -1 ; end

        # 

        # LABEL: LancesRoomLanceEndBattleScript
        # self.EndTrainerBattle()
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, ResetLanceScript
        self.A = TEXT_LANCESROOM_LANCE
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: WalkToLance
        # ; Moves the player down the hallway to Lance's room.

        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.HL = wSimulatedJoypadStatesEnd
        self.DE = WalkToLance_RLEList
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_LANCESROOM_PLAYER_IS_MOVING
        # 	ld [wLancesRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: WalkToLance_RLEList
        # 	db PAD_UP, 12

        # 	db PAD_LEFT, 12

        # 	db PAD_DOWN, 7

        # 	db PAD_LEFT, 6

        # 	db -1 ; end

        # 

        # LABEL: LancesRoomPlayerIsMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = 0  #  SCRIPT_LANCESROOM_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wLancesRoomCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: LancesRoom_TextPointers
        # 	def_text_pointers

        # 	dw_const LancesRoomLanceText, TEXT_LANCESROOM_LANCE

        # 

        # LABEL: LancesRoomTrainerHeaders
        # 	def_trainers

        # LABEL: LancesRoomTrainerHeader0
        # 	trainer EVENT_BEAT_LANCES_ROOM_TRAINER_0, 0, LancesRoomLanceBeforeBattleText, LancesRoomLanceEndBattleText, LancesRoomLanceAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: LancesRoomLanceText
        # 	text_asm

        self.HL = LancesRoomTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: LancesRoomLanceBeforeBattleText
        # 	text_far _LancesRoomLanceBeforeBattleText

        # 	text_end

        # 

        # LABEL: LancesRoomLanceEndBattleText
        # 	text_far _LancesRoomLanceEndBattleText

        # 	text_end

        # 

        # LABEL: LancesRoomLanceAfterBattleText
        # 	text_far _LancesRoomLanceAfterBattleText

        # 	text_asm

        # 	SetEvent EVENT_BEAT_LANCE

        # Jump to TextScriptEnd

