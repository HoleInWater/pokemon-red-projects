class Z80_scripts_Route8Gate:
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
        # LABEL: Route8Gate_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route8Gate_ScriptPointers
        self.A = [wRoute8GateCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: Route8Gate_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route8GateDefaultScript,      SCRIPT_ROUTE8GATE_DEFAULT

        # 	dw_const Route8GatePlayerMovingScript, SCRIPT_ROUTE8GATE_PLAYER_MOVING

        # 

        # LABEL: Route8GateMovePlayerRightScript
        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.A = PAD_RIGHT
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = 0
        # 	ld [wSpritePlayerStateData2MovementByte1], a

        # 	ld [wOverrideSimulatedJoypadStatesMask], a

        return
        # 

        # LABEL: Route8GateDefaultScript
        self.A = [wStatusFlags1]
        # 	bit BIT_GAVE_SAFFRON_GUARDS_DRINK, a

        # 	ret nz

        self.HL = .PlayerInCoordsArray
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = PLAYER_DIR_LEFT
        # 	ld [wPlayerMovingDirection], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	farcall RemoveGuardDrink

        # 	ldh a, [hItemToRemoveID]

        self.A = self.A & self.A
        # Jump to nz, .have_drink
        self.A = TEXT_ROUTE8GATE_GUARD_GEE_IM_THIRSTY
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Route8GateMovePlayerRightScript()
        self.A = SCRIPT_ROUTE8GATE_PLAYER_MOVING
        # 	ld [wRoute8GateCurScript], a

        return
        # .have_drink

        self.HL = wStatusFlags1
        # 	set BIT_GAVE_SAFFRON_GUARDS_DRINK, [hl]

        self.A = TEXT_ROUTE8GATE_GUARD_GIVE_DRINK
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: .PlayerInCoordsArray
        # 	dbmapcoord  2,  3

        # 	dbmapcoord  2,  4

        # 	db -1 ; end

        # 

        # LABEL: Route8GatePlayerMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wRoute8GateCurScript], a

        return
        # 

        # LABEL: Route8Gate_TextPointers
        # 	def_text_pointers

        # 	dw_const SaffronGateGuardText,             TEXT_ROUTE8GATE_GUARD

        # 	dw_const SaffronGateGuardGeeImThirstyText, TEXT_ROUTE8GATE_GUARD_GEE_IM_THIRSTY

        # 	dw_const SaffronGateGuardGiveDrinkText,    TEXT_ROUTE8GATE_GUARD_GIVE_DRINK


