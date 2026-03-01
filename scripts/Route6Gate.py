class Z80_scripts_Route6Gate:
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
        # LABEL: Route6Gate_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route6Gate_ScriptPointers
        self.A = [wRoute6GateCurScript]
        # self.CallFunctionInTable()
        return
        # 

        # LABEL: Route6Gate_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route6GateDefaultScript,      SCRIPT_ROUTE6GATE_DEFAULT

        # 	dw_const Route6GatePlayerMovingScript, SCRIPT_ROUTE6GATE_PLAYER_MOVING

        # 

        # LABEL: Route6GateDefaultScript
        self.A = [wStatusFlags1]
        # 	bit BIT_GAVE_SAFFRON_GUARDS_DRINK, a

        # 	ret nz

        self.HL = .PlayerInCoordsArray
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = PLAYER_DIR_RIGHT
        # 	ld [wPlayerMovingDirection], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	farcall RemoveGuardDrink

        # 	ldh a, [hItemToRemoveID]

        self.A = self.A & self.A
        # Jump to nz, .have_drink
        self.A = TEXT_ROUTE6GATE_GUARD_GEE_IM_THIRSTY
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Route6GateMovePlayerDownScript()
        self.A = SCRIPT_ROUTE6GATE_PLAYER_MOVING
        # 	ld [wRoute6GateCurScript], a

        return
        # .have_drink

        self.HL = wStatusFlags1
        # 	set BIT_GAVE_SAFFRON_GUARDS_DRINK, [hl]

        self.A = TEXT_ROUTE6GATE_GUARD_GIVE_DRINK
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: .PlayerInCoordsArray
        # 	dbmapcoord  3,  2

        # 	dbmapcoord  4,  2

        # 	db -1 ; end

        # 

        # LABEL: Route6GatePlayerMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wRoute6GateCurScript], a

        return
        # 

        # LABEL: Route6GateMovePlayerDownScript
        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.A = PAD_DOWN
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = 0
        # 	ld [wSpritePlayerStateData2MovementByte1], a

        # 	ld [wOverrideSimulatedJoypadStatesMask], a

        return
        # 

        # LABEL: Route6Gate_TextPointers
        # 	def_text_pointers

        # 	dw_const SaffronGateGuardText,             TEXT_ROUTE6GATE_GUARD

        # 	dw_const SaffronGateGuardGeeImThirstyText, TEXT_ROUTE6GATE_GUARD_GEE_IM_THIRSTY

        # 	dw_const SaffronGateGuardGiveDrinkText,    TEXT_ROUTE6GATE_GUARD_GIVE_DRINK


