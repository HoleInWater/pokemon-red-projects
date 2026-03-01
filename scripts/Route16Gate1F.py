class Z80_scripts_Route16Gate1F:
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
        # LABEL: Route16Gate1F_Script
        self.HL = wStatusFlags6
        # 	res BIT_ALWAYS_ON_BIKE, [hl]

        # self.EnableAutoTextBoxDrawing()
        self.A = [wRoute16Gate1FCurScript]
        self.HL = Route16Gate1F_ScriptPointers
        # Jump to CallFunctionInTable
        # 

        # LABEL: Route16Gate1F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route16Gate1FDefaultScript,           SCRIPT_ROUTE16GATE1F_DEFAULT

        # 	dw_const Route16Gate1FPlayerMovingUpScript,    SCRIPT_ROUTE16GATE1F_PLAYER_MOVING_UP

        # 	dw_const Route16Gate1FGuardScript,             SCRIPT_ROUTE16GATE1F_GUARD

        # 	dw_const Route16Gate1FPlayerMovingRightScript, SCRIPT_ROUTE16GATE1F_PLAYER_MOVING_RIGHT

        # 

        # LABEL: Route16Gate1FDefaultScript
        # self.Route16Gate1FIsBicycleInBagScript()
        # 	ret nz

        self.HL = .StopsPlayerCoords
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = TEXT_ROUTE16GATE1F_GUARD_WAIT_UP
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = [wCoordIndex]
        # Compare A with $1
        # Jump to z, .next_to_counter
        self.A = [wCoordIndex]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.B = 0x0
        self.C = self.A
        self.A = PAD_UP
        self.HL = wSimulatedJoypadStatesEnd
        # self.FillMemory()
        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_ROUTE16GATE1F_PLAYER_MOVING_UP
        # 	ld [wRoute16Gate1FCurScript], a

        return
        # .next_to_counter

        self.A = SCRIPT_ROUTE16GATE1F_GUARD
        # 	ld [wRoute16Gate1FCurScript], a

        return
        # 

        # LABEL: .StopsPlayerCoords
        # 	dbmapcoord  4,  7

        # 	dbmapcoord  4,  8

        # 	dbmapcoord  4,  9

        # 	dbmapcoord  4, 10

        # 	db -1 ; end

        # 

        # LABEL: Route16Gate1FPlayerMovingUpScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 

        # LABEL: Route16Gate1FGuardScript
        self.A = TEXT_ROUTE16GATE1F_GUARD
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = PAD_RIGHT
        # 	ld [wSimulatedJoypadStatesEnd], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_ROUTE16GATE1F_PLAYER_MOVING_RIGHT
        # 	ld [wRoute16Gate1FCurScript], a

        return
        # 

        # LABEL: Route16Gate1FPlayerMovingRightScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.HL = wStatusFlags5
        # 	res BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.A = SCRIPT_ROUTE16GATE1F_DEFAULT
        # 	ld [wRoute16Gate1FCurScript], a

        return
        # 

        # LABEL: Route16Gate1FIsBicycleInBagScript
        self.B = BICYCLE
        # Jump to IsItemInBag
        # 

        # LABEL: Route16Gate1F_TextPointers
        # 	def_text_pointers

        # 	dw_const Route16Gate1FGuardText,       TEXT_ROUTE16GATE1F_GUARD

        # 	dw_const Route16Gate1FGamblerText,     TEXT_ROUTE16GATE1F_GAMBLER

        # 	dw_const Route16Gate1FGuardWaitUpText, TEXT_ROUTE16GATE1F_GUARD_WAIT_UP

        # 

        # LABEL: Route16Gate1FGuardText
        # 	text_asm

        # self.Route16Gate1FIsBicycleInBagScript()
        # Jump to z, .no_bike
        self.HL = .CyclingRoadExplanationText
        # self.PrintText()
        # Jump to .text_script_end
        # .no_bike

        self.HL = .NoPedestriansAllowedText
        # self.PrintText()
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .NoPedestriansAllowedText
        # 	text_far _Route16Gate1FGuardNoPedestriansAllowedText

        # 	text_end

        # 

        # LABEL: .CyclingRoadExplanationText
        # 	text_far _Route16Gate1FGuardCyclingRoadExplanationText

        # 	text_end

        # 

        # LABEL: Route16Gate1FGuardWaitUpText
        # 	text_far _Route16Gate1FGuardWaitUpText

        # 	text_end

        # 

        # LABEL: Route16Gate1FGamblerText
        # 	text_far _Route16Gate1FGamblerText

        # 	text_end


