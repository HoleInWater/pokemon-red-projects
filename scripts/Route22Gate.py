class Z80_scripts_Route22Gate:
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
        # LABEL: Route22Gate_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route22Gate_ScriptPointers
        self.A = [wRoute22GateCurScript]
        # self.CallFunctionInTable()
        self.A = [wYCoord]
        # Compare A with 4
        self.A = ROUTE_23
        # Jump to c, .set_last_map
        self.A = ROUTE_22
        # .set_last_map

        # 	ld [wLastMap], a

        return
        # 

        # LABEL: Route22Gate_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route22GateDefaultScript,      SCRIPT_ROUTE22GATE_DEFAULT

        # 	dw_const Route22GatePlayerMovingScript, SCRIPT_ROUTE22GATE_PLAYER_MOVING

        # 	dw_const Route22GateNoopScript,         SCRIPT_ROUTE22GATE_NOOP

        # 

        # LABEL: Route22GateDefaultScript
        self.HL = Route22GateScriptCoords
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = TEXT_ROUTE22GATE_GUARD
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: Route22GateScriptCoords
        # 	dbmapcoord  4,  2

        # 	dbmapcoord  5,  2

        # 	db -1 ; end

        # 

        # LABEL: Route22GateMovePlayerDownScript
        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = PAD_DOWN
        # 	ld [wSimulatedJoypadStatesEnd], a

        # 	ld [wSpritePlayerStateData1FacingDirection], a

        # 	ld [wJoyIgnore], a

        # Jump to StartSimulatingJoypadStates
        # 

        # LABEL: Route22GatePlayerMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        # self.Delay3()
        self.A = SCRIPT_ROUTE22GATE_DEFAULT
        # 	ld [wRoute22GateCurScript], a

        # LABEL: Route22GateNoopScript
        return
        # 

        # LABEL: Route22Gate_TextPointers
        # 	def_text_pointers

        # 	dw_const Route22GateGuardText, TEXT_ROUTE22GATE_GUARD

        # 

        # LABEL: Route22GateGuardText
        # 	text_asm

        self.A = [wObtainedBadges]
        # 	bit BIT_BOULDERBADGE, a

        # Jump to nz, .has_boulderbadge
        self.HL = Route22GateGuardNoBoulderbadgeText
        # self.PrintText()
        # self.Route22GateMovePlayerDownScript()
        self.A = SCRIPT_ROUTE22GATE_PLAYER_MOVING
        # Jump to .set_current_script
        # .has_boulderbadge

        self.HL = Route22GateGuardGoRightAheadText
        # self.PrintText()
        self.A = SCRIPT_ROUTE22GATE_NOOP
        # .set_current_script

        # 	ld [wRoute22GateCurScript], a

        # Jump to TextScriptEnd
        # 

        # LABEL: Route22GateGuardNoBoulderbadgeText
        # 	text_far _Route22GateGuardNoBoulderbadgeText

        # 	text_asm

        self.A = SFX_DENIED
        # self.PlaySoundWaitForCurrent()
        # self.WaitForSoundToFinish()
        self.HL = Route22GateGuardICantLetYouPassText
        return
        # 

        # LABEL: Route22GateGuardICantLetYouPassText
        # 	text_far _Route22GateGuardICantLetYouPassText

        # 	text_end

        # 

        # LABEL: Route22GateGuardGoRightAheadText
        # 	text_far _Route22GateGuardGoRightAheadText

        # 	sound_get_item_1

        # 	text_end


