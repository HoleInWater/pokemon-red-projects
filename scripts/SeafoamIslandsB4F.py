class Z80_scripts_SeafoamIslandsB4F:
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
        # LABEL: SeafoamIslandsB4F_Script
        # self.EnableAutoTextBoxDrawing()
        self.A = [wSeafoamIslandsB4FCurScript]
        self.HL = SeafoamIslandsB4F_ScriptPointers
        # Jump to CallFunctionInTable
        # 

        # LABEL: SeafoamIslandsB4FResetScript
        self.A = 0
        # 	ld [wSeafoamIslandsB4FCurScript], a

        # 	ld [wJoyIgnore], a

        return
        # 

        # LABEL: SeafoamIslandsB4F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const SeafoamIslandsB4FDefaultScript,       SCRIPT_SEAFOAMISLANDSB4F_DEFAULT

        # 	dw_const SeafoamIslandsB4FObjectMoving1Script, SCRIPT_SEAFOAMISLANDSB4F_OBJECT_MOVING1

        # 	dw_const SeafoamIslandsB4FMoveObjectScript,    SCRIPT_SEAFOAMISLANDSB4F_MOVE_OBJECT

        # 	dw_const SeafoamIslandsB4FObjectMoving2Script, SCRIPT_SEAFOAMISLANDSB4F_OBJECT_MOVING2

        # 	dw_const SeafoamIslandsB4FObjectMoving3Script, SCRIPT_SEAFOAMISLANDSB4F_OBJECT_MOVING3

        # 	EXPORT SCRIPT_SEAFOAMISLANDSB4F_MOVE_OBJECT ; used by engine/overworld/player_state.asm

        # 

        # LABEL: SeafoamIslandsB4FObjectMoving3Script
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, SeafoamIslandsB4FResetScript
        # self.EndTrainerBattle()
        self.A = SCRIPT_SEAFOAMISLANDSB4F_DEFAULT
        # 	ld [wSeafoamIslandsB4FCurScript], a

        return
        # 

        # LABEL: SeafoamIslandsB4FDefaultScript
        # 	CheckBothEventsSet EVENT_SEAFOAM3_BOULDER1_DOWN_HOLE, EVENT_SEAFOAM3_BOULDER2_DOWN_HOLE

        # 	ret z

        self.HL = .Coords
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = [wCoordIndex]
        # Compare A with $3
        # Jump to nc, .only1UpInputNeeded
        self.A = PAD_UP
        # 	ld [wSimulatedJoypadStatesEnd + 1], a

        self.A = 2
        # Jump to .forcePlayerUpFromSurfExit
        # .only1UpInputNeeded

        self.A = 1
        # .forcePlayerUpFromSurfExit

        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = PAD_UP
        # 	ld [wSimulatedJoypadStatesEnd], a

        # self.StartSimulatingJoypadStates()
        self.HL = wStatusFlags7
        # 	res BIT_FORCED_WARP, [hl]

        self.A = SCRIPT_SEAFOAMISLANDSB4F_OBJECT_MOVING1
        # 	ld [wSeafoamIslandsB4FCurScript], a

        return
        # 

        # .Coords

        # 	dbmapcoord 20, 17

        # 	dbmapcoord 21, 17

        # 	dbmapcoord 20, 16

        # 	dbmapcoord 21, 16

        # 	db -1 ; end

        # 

        # LABEL: SeafoamIslandsB4FObjectMoving1Script
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_SEAFOAMISLANDSB4F_DEFAULT
        # 	ld [wSeafoamIslandsB4FCurScript], a

        return
        # 

        # LABEL: SeafoamIslandsB4FMoveObjectScript
        # 	CheckBothEventsSet EVENT_SEAFOAM4_BOULDER1_DOWN_HOLE, EVENT_SEAFOAM4_BOULDER2_DOWN_HOLE

        self.A = SCRIPT_SEAFOAMISLANDSB4F_DEFAULT
        # Jump to z, .playerNotInStrongCurrent
        self.HL = .Coords
        # self.ArePlayerCoordsInArray()
        self.A = SCRIPT_SEAFOAMISLANDSB4F_DEFAULT
        # Jump to nc, .playerNotInStrongCurrent
        self.A = [wCoordIndex]
        # Compare A with $1
        # Jump to nz, .nearRightBoulder
        self.DE = .RLEList_StrongCurrentNearLeftBoulder
        # Jump to .forceSurfMovement
        # .nearRightBoulder

        self.DE = .RLEList_StrongCurrentNearRightBoulder
        # .forceSurfMovement

        self.HL = wSimulatedJoypadStatesEnd
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_SEAFOAMISLANDSB4F_OBJECT_MOVING2
        # .playerNotInStrongCurrent

        # 	ld [wSeafoamIslandsB4FCurScript], a

        return
        # 

        # .Coords

        # 	dbmapcoord  4, 14

        # 	dbmapcoord  5, 14

        # 	db -1 ; end

        # 

        # LABEL: .RLEList_StrongCurrentNearRightBoulder
        # 	db PAD_UP, 3

        # 	db PAD_RIGHT, 2

        # 	db PAD_UP, 1

        # 	db -1 ; end

        # 

        # LABEL: .RLEList_StrongCurrentNearLeftBoulder
        # 	db PAD_UP, 3

        # 	db PAD_RIGHT, 3

        # 	db PAD_UP, 1

        # 	db -1 ; end

        # 

        # LABEL: SeafoamIslandsB4FObjectMoving2Script
        self.A = [wSimulatedJoypadStatesIndex]
        self.B = self.A
        # Compare A with $1
        # self.z, .doneForcedSurfMovement()
        self.A = self.B
        self.A = self.A & self.A
        # 	ret nz

        self.A = SCRIPT_SEAFOAMISLANDSB4F_DEFAULT
        # 	ld [wSeafoamIslandsB4FCurScript], a

        return
        # 

        # LABEL: .doneForcedSurfMovement
        self.A = 0
        # 	ld [wWalkBikeSurfState], a

        # 	ld [wWalkBikeSurfStateCopy], a

        # Jump to ForceBikeOrSurf
        # 

        # LABEL: SeafoamIslandsB4F_TextPointers
        # 	def_text_pointers

        # 	dw_const BoulderText,                       TEXT_SEAFOAMISLANDSB4F_BOULDER1

        # 	dw_const BoulderText,                       TEXT_SEAFOAMISLANDSB4F_BOULDER2

        # 	dw_const SeafoamIslandsB4FArticunoText,     TEXT_SEAFOAMISLANDSB4F_ARTICUNO

        # 	dw_const SeafoamIslandsB4FBouldersSignText, TEXT_SEAFOAMISLANDSB4F_BOULDERS_SIGN

        # 	dw_const SeafoamIslandsB4FDangerSignText,   TEXT_SEAFOAMISLANDSB4F_DANGER_SIGN

        # 

        # ; Articuno is object 3, but its event flag is bit 2.

        # ; This is not a problem because its sight range is 0, and

        # ; trainer headers were not stored by ExecuteCurMapScriptInTable.

        # 	def_trainers 2

        # LABEL: ArticunoTrainerHeader
        # 	trainer EVENT_BEAT_ARTICUNO, 0, SeafoamIslandsB4FArticunoBattleText, SeafoamIslandsB4FArticunoBattleText, SeafoamIslandsB4FArticunoBattleText

        # 	db -1 ; end

        # 

        # LABEL: SeafoamIslandsB4FArticunoText
        # 	text_asm

        self.HL = ArticunoTrainerHeader
        # self.TalkToTrainer()
        self.A = SCRIPT_SEAFOAMISLANDSB4F_OBJECT_MOVING3
        # 	ld [wSeafoamIslandsB4FCurScript], a

        # Jump to TextScriptEnd
        # 

        # LABEL: SeafoamIslandsB4FArticunoBattleText
        # 	text_far _SeafoamIslandsB4FArticunoBattleText

        # 	text_asm

        self.A = ARTICUNO
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: SeafoamIslandsB4FBouldersSignText
        # 	text_far _SeafoamIslandsB4FBouldersSignText

        # 	text_end

        # 

        # LABEL: SeafoamIslandsB4FDangerSignText
        # 	text_far _SeafoamIslandsB4FDangerSignText

        # 	text_end


