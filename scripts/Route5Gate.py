class Z80_scripts_Route5Gate:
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
        # LABEL: Route5Gate_Script
        # self.EnableAutoTextBoxDrawing()
        self.A = [wRoute5GateCurScript]
        self.HL = Route5Gate_ScriptPointers
        # Jump to CallFunctionInTable
        # 

        # LABEL: Route5Gate_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route5GateDefaultScript,      SCRIPT_ROUTE5GATE_DEFAULT

        # 	dw_const Route5GatePlayerMovingScript, SCRIPT_ROUTE5GATE_PLAYER_MOVING

        # 

        # LABEL: Route5GateMovePlayerUpScript
        self.A = PAD_UP
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        # Jump to StartSimulatingJoypadStates
        # 

        # LABEL: Route5GateDefaultScript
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
        self.A = TEXT_ROUTE5GATE_GUARD_GEE_IM_THIRSTY
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Route5GateMovePlayerUpScript()
        self.A = SCRIPT_ROUTE5GATE_PLAYER_MOVING
        # 	ld [wRoute5GateCurScript], a

        return
        # .have_drink

        self.A = TEXT_ROUTE5GATE_GUARD_GIVE_DRINK
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.HL = wStatusFlags1
        # 	set BIT_GAVE_SAFFRON_GUARDS_DRINK, [hl]

        return
        # 

        # LABEL: .PlayerInCoordsArray
        # 	dbmapcoord  3,  3

        # 	dbmapcoord  4,  3

        # 	db -1 ; end

        # 

        # LABEL: Route5GatePlayerMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wRoute5GateCurScript], a

        return
        # 

        # LABEL: Route5Gate_TextPointers
        # 	def_text_pointers

        # 	dw_const SaffronGateGuardText,             TEXT_ROUTE5GATE_GUARD

        # 	dw_const SaffronGateGuardGeeImThirstyText, TEXT_ROUTE5GATE_GUARD_GEE_IM_THIRSTY

        # 	dw_const SaffronGateGuardGiveDrinkText,    TEXT_ROUTE5GATE_GUARD_GIVE_DRINK

        # 

        # LABEL: SaffronGateGuardText
        # 	text_asm

        self.A = [wStatusFlags1]
        # 	bit BIT_GAVE_SAFFRON_GUARDS_DRINK, a

        # Jump to nz, .thanks_for_drink
        # 	farcall RemoveGuardDrink

        # 	ldh a, [hItemToRemoveID]

        self.A = self.A & self.A
        # Jump to nz, .have_drink
        self.HL = SaffronGateGuardGeeImThirstyText
        # self.PrintText()
        # self.Route5GateMovePlayerUpScript()
        self.A = SCRIPT_ROUTE5GATE_PLAYER_MOVING
        # 	ld [wRoute5GateCurScript], a

        # Jump to TextScriptEnd
        # 

        # .have_drink

        self.HL = SaffronGateGuardGiveDrinkText
        # self.PrintText()
        self.HL = wStatusFlags1
        # 	set BIT_GAVE_SAFFRON_GUARDS_DRINK, [hl]

        # Jump to TextScriptEnd
        # 

        # .thanks_for_drink

        self.HL = SaffronGateGuardThanksForTheDrinkText
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: SaffronGateGuardGeeImThirstyText
        # 	text_far _SaffronGateGuardGeeImThirstyText

        # 	text_end

        # 

        # LABEL: SaffronGateGuardGiveDrinkText
        # 	text_far _SaffronGateGuardImParchedText

        # 	sound_get_key_item

        # 	text_far _SaffronGateGuardYouCanGoOnThroughText

        # 	text_end

        # 

        # LABEL: SaffronGateGuardThanksForTheDrinkText
        # 	text_far _SaffronGateGuardThanksForTheDrinkText

        # 	text_end


