class Z80_scripts_SeafoamIslandsB3F:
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
        # LABEL: SeafoamIslandsB3F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = wMiscFlags
        # 	bit BIT_PUSHED_BOULDER, [hl]

        # 	res BIT_PUSHED_BOULDER, [hl]

        # Jump to z, .noBoulderWasPushed
        self.HL = Seafoam4HolesCoords
        # self.CheckBoulderCoords()
        # 	ret nc

        # 	EventFlagAddress hl, EVENT_SEAFOAM4_BOULDER1_DOWN_HOLE

        self.A = [wCoordIndex]
        # Compare A with $1
        # Jump to nz, .boulder2FellDownHole
        # 	SetEventReuseHL EVENT_SEAFOAM4_BOULDER1_DOWN_HOLE

        self.A = HS_SEAFOAM_ISLANDS_B3F_BOULDER_1
        # 	ld [wObjectToHide], a

        self.A = HS_SEAFOAM_ISLANDS_B4F_BOULDER_1
        # 	ld [wObjectToShow], a

        # Jump to .hideAndShowBoulderObjects
        # .boulder2FellDownHole

        # 	SetEventAfterBranchReuseHL EVENT_SEAFOAM4_BOULDER2_DOWN_HOLE, EVENT_SEAFOAM4_BOULDER1_DOWN_HOLE

        self.A = HS_SEAFOAM_ISLANDS_B3F_BOULDER_2
        # 	ld [wObjectToHide], a

        self.A = HS_SEAFOAM_ISLANDS_B4F_BOULDER_2
        # 	ld [wObjectToShow], a

        # .hideAndShowBoulderObjects

        self.A = [wObjectToHide]
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = [wObjectToShow]
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        # Jump to .runCurrentMapScript
        # .noBoulderWasPushed

        self.A = SEAFOAM_ISLANDS_B4F
        # 	ld [wDungeonWarpDestinationMap], a

        self.HL = Seafoam4HolesCoords
        # self.IsPlayerOnDungeonWarp()
        self.A = [wStatusFlags6]
        # 	bit BIT_DUNGEON_WARP, a

        # 	ret nz

        # .runCurrentMapScript

        self.HL = SeafoamIslandsB3F_ScriptPointers
        self.A = [wSeafoamIslandsB3FCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: Seafoam4HolesCoords
        # 	dbmapcoord  3, 16

        # 	dbmapcoord  6, 16

        # 	db -1 ; end

        # 

        # LABEL: SeafoamIslandsB3F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const SeafoamIslandsB3FDefaultScript,       SCRIPT_SEAFOAMISLANDSB3F_DEFAULT

        # 	dw_const SeafoamIslandsB3FObjectMoving1Script, SCRIPT_SEAFOAMISLANDSB3F_OBJECT_MOVING1

        # 	dw_const SeafoamIslandsB3FMoveObjectScript,    SCRIPT_SEAFOAMISLANDSB3F_MOVE_OBJECT

        # 	dw_const SeafoamIslandsB3FObjectMoving2Script, SCRIPT_SEAFOAMISLANDSB3F_OBJECT_MOVING2

        # 	EXPORT SCRIPT_SEAFOAMISLANDSB3F_MOVE_OBJECT ; used by engine/overworld/player_state.asm

        # 

        # LABEL: SeafoamIslandsB3FDefaultScript
        # 	CheckBothEventsSet EVENT_SEAFOAM3_BOULDER1_DOWN_HOLE, EVENT_SEAFOAM3_BOULDER2_DOWN_HOLE

        # 	ret z

        self.A = [wYCoord]
        # Compare A with 8
        # 	ret nz

        self.A = [wXCoord]
        # Compare A with 15
        # 	ret nz

        self.HL = wSimulatedJoypadStatesEnd
        self.DE = RLEList_ForcedSurfingStrongCurrentNearSteps
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.HL = wStatusFlags7
        # 	set BIT_FORCED_WARP, [hl]

        self.A = SCRIPT_SEAFOAMISLANDSB3F_OBJECT_MOVING1
        # 	ld [wSeafoamIslandsB3FCurScript], a

        return
        # 

        # LABEL: RLEList_ForcedSurfingStrongCurrentNearSteps
        # 	db PAD_DOWN, 6

        # 	db PAD_RIGHT, 5

        # 	db PAD_DOWN, 3

        # 	db -1 ; end

        # 

        # LABEL: SeafoamIslandsB3FObjectMoving1Script
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.A = SCRIPT_SEAFOAMISLANDSB3F_DEFAULT
        # 	ld [wSeafoamIslandsB3FCurScript], a

        return
        # 

        # LABEL: SeafoamIslandsB3FMoveObjectScript
        # 	CheckBothEventsSet EVENT_SEAFOAM3_BOULDER1_DOWN_HOLE, EVENT_SEAFOAM3_BOULDER2_DOWN_HOLE

        # 	ret z

        self.A = [wXCoord]
        # Compare A with 18
        # Jump to z, .playerFellThroughHoleLeft
        # Compare A with 19
        self.A = SCRIPT_SEAFOAMISLANDSB3F_DEFAULT
        # Jump to nz, .playerNotInStrongCurrent
        self.DE = .RLEList_StrongCurrentNearRightBoulder
        # Jump to .forceSurfMovement
        # .playerFellThroughHoleLeft

        self.DE = .RLEList_StrongCurrentNearLeftBoulder
        # .forceSurfMovement

        self.HL = wSimulatedJoypadStatesEnd
        # self.DecodeRLEList()
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = 0
        # 	ld [wSpritePlayerStateData2MovementByte1], a

        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.HL = wStatusFlags7
        # 	set BIT_FORCED_WARP, [hl]

        self.A = SCRIPT_SEAFOAMISLANDSB3F_OBJECT_MOVING2
        # .playerNotInStrongCurrent

        # 	ld [wSeafoamIslandsB3FCurScript], a

        return
        # 

        # LABEL: .RLEList_StrongCurrentNearRightBoulder
        # 	db PAD_DOWN, 6

        # 	db PAD_RIGHT, 2

        # 	db PAD_DOWN, 4

        # 	db PAD_LEFT, 1

        # 	db -1 ; end

        # 

        # LABEL: .RLEList_StrongCurrentNearLeftBoulder
        # 	db PAD_DOWN, 6

        # 	db PAD_RIGHT, 2

        # 	db PAD_DOWN, 4

        # 	db -1 ; end

        # 

        # LABEL: SeafoamIslandsB3FObjectMoving2Script
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.A = SCRIPT_SEAFOAMISLANDSB3F_DEFAULT
        # 	ld [wSeafoamIslandsB3FCurScript], a

        return
        # 

        # LABEL: SeafoamIslandsB3F_TextPointers
        # 	def_text_pointers

        # 	dw_const BoulderText, TEXT_SEAFOAMISLANDSB3F_BOULDER1

        # 	dw_const BoulderText, TEXT_SEAFOAMISLANDSB3F_BOULDER2

        # 	dw_const BoulderText, TEXT_SEAFOAMISLANDSB3F_BOULDER3

        # 	dw_const BoulderText, TEXT_SEAFOAMISLANDSB3F_BOULDER4

        # 	dw_const BoulderText, TEXT_SEAFOAMISLANDSB3F_BOULDER5

        # 	dw_const BoulderText, TEXT_SEAFOAMISLANDSB3F_BOULDER6


