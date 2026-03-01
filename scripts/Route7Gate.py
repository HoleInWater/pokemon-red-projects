class Z80_scripts_Route7Gate:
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
        # LABEL: Route7Gate_Script
        # self.EnableAutoTextBoxDrawing()
        self.A = [wRoute7GateCurScript]
        self.HL = Route7Gate_ScriptPointers
        # self.CallFunctionInTable()
        return
        # 

        # LABEL: Route7Gate_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route7DefaultScript,      SCRIPT_ROUTE7GATE_DEFAULT

        # 	dw_const Route7PlayerMovingScript, SCRIPT_ROUTE7GATE_PLAYER_MOVING

        # 

        # LABEL: Route7GateMovePlayerLeftScript
        self.HL = wStatusFlags5
        # 	set BIT_SCRIPTED_MOVEMENT_STATE, [hl]

        self.A = PAD_LEFT
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = 0
        # 	ld [wSpritePlayerStateData2MovementByte1], a

        # 	ld [wOverrideSimulatedJoypadStatesMask], a

        return
        # 

        # LABEL: Route7DefaultScript
        self.A = [wStatusFlags1]
        # 	bit BIT_GAVE_SAFFRON_GUARDS_DRINK, a

        # 	ret nz

        self.HL = .PlayerInCoordsArray
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = PLAYER_DIR_UP
        # 	ld [wPlayerMovingDirection], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	farcall RemoveGuardDrink

        # 	ldh a, [hItemToRemoveID]

        self.A = self.A & self.A
        # Jump to nz, .have_drink
        self.A = TEXT_ROUTE7GATE_GUARD_GEE_IM_THIRSTY
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Route7GateMovePlayerLeftScript()
        self.A = SCRIPT_ROUTE7GATE_PLAYER_MOVING
        # 	ld [wRoute7GateCurScript], a

        return
        # .have_drink

        self.A = TEXT_ROUTE7GATE_GUARD_GIVE_DRINK
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.HL = wStatusFlags1
        # 	set BIT_GAVE_SAFFRON_GUARDS_DRINK, [hl]

        return
        # 

        # LABEL: .PlayerInCoordsArray
        # 	dbmapcoord  3,  3

        # 	dbmapcoord  3,  4

        # 	db -1 ; end

        # 

        # LABEL: Route7PlayerMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wRoute7GateCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: Route7Gate_TextPointers
        # 	def_text_pointers

        # 	dw_const SaffronGateGuardText,             TEXT_ROUTE7GATE_GUARD

        # 	dw_const SaffronGateGuardGeeImThirstyText, TEXT_ROUTE7GATE_GUARD_GEE_IM_THIRSTY

        # 	dw_const SaffronGateGuardGiveDrinkText,    TEXT_ROUTE7GATE_GUARD_GIVE_DRINK


