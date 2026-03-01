class Z80_scripts_HallOfFame:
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
        # LABEL: HallOfFame_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = HallOfFame_ScriptPointers
        self.A = [wHallOfFameCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: HallofFameRoomClearScripts
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wHallOfFameCurScript], a

        return
        # 

        # LABEL: HallOfFame_ScriptPointers
        # 	def_script_pointers

        # 	dw_const HallOfFameDefaultScript,            SCRIPT_HALLOFFAME_DEFAULT

        # 	dw_const HallOfFameOakCongratulationsScript, SCRIPT_HALLOFFAME_OAK_CONGRATULATIONS

        # 	dw_const HallOfFameResetEventsAndSaveScript, SCRIPT_HALLOFFAME_RESET_EVENTS_AND_SAVE

        # 	dw_const HallOfFameNoopScript,               SCRIPT_HALLOFFAME_NOOP

        # 

        # LABEL: HallOfFameNoopScript
        return
        # 

        # LABEL: HallOfFameResetEventsAndSaveScript
        # self.Delay3()
        self.A = [wLetterPrintingDelayFlags]
        # Stack operation: push af
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	predef HallOfFamePC

        # Stack operation: pop af
        # 	ld [wLetterPrintingDelayFlags], a

        self.HL = wStatusFlags7
        # 	res BIT_NO_MAP_MUSIC, [hl]

        # 	ASSERT wStatusFlags7 + 1 == wElite4Flags

        self.HL = (self.HL + 1) & 0xFF
        # 	set BIT_UNUSED_BEAT_ELITE_4, [hl] ; unused

        self.A = 0  #  SCRIPT_*_DEFAULT
        self.HL = wLoreleisRoomCurScript
        # 	ld [hli], a ; wLoreleisRoomCurScript

        # 	ld [hli], a ; wBrunosRoomCurScript

        # 	ld [hl], a ; wAgathasRoomCurScript

        # 	ld [wLancesRoomCurScript], a

        # 	ld [wHallOfFameCurScript], a

        # 	; Elite 4 events

        # 	ResetEventRange INDIGO_PLATEAU_EVENTS_START, INDIGO_PLATEAU_EVENTS_END, 1

        self.A = 0
        # 	ld [wHallOfFameCurScript], a

        self.A = PALLET_TOWN
        # 	ld [wLastBlackoutMap], a

        # 	farcall SaveGameData

        self.B = 5
        # .delayLoop

        self.C = 600 / 5
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .delayLoop
        # self.WaitForTextScrollButtonPress()
        # Jump to Init
        # 

        # LABEL: HallOfFameDefaultScript
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.HL = wSimulatedJoypadStatesEnd
        self.DE = HallOfFameEntryMovement
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_HALLOFFAME_OAK_CONGRATULATIONS
        # 	ld [wHallOfFameCurScript], a

        return
        # 

        # LABEL: HallOfFameEntryMovement
        # 	db PAD_UP, 5

        # 	db -1 ; end

        # 

        # LABEL: HallOfFameOakCongratulationsScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.A = PLAYER_DIR_RIGHT
        # 	ld [wPlayerMovingDirection], a

        self.A = HALLOFFAME_OAK
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.A = SPRITE_FACING_LEFT
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        # self.Delay3()
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = (self.A + 1) & 0xFF  #  PLAYER_DIR_RIGHT
        # 	ld [wPlayerMovingDirection], a

        self.A = TEXT_HALLOFFAME_OAK
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = HS_CERULEAN_CAVE_GUY
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = SCRIPT_HALLOFFAME_RESET_EVENTS_AND_SAVE
        # 	ld [wHallOfFameCurScript], a

        return
        # 

        # LABEL: HallOfFame_TextPointers
        # 	def_text_pointers

        # 	dw_const HallOfFameOakText, TEXT_HALLOFFAME_OAK

        # 

        # LABEL: HallOfFameOakText
        # 	text_far _HallOfFameOakText

        # 	text_end


