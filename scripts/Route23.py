class Z80_scripts_Route23:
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
        # LABEL: Route23_Script
        # self.Route23SetVictoryRoadBoulders()
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route23_ScriptPointers
        self.A = [wRoute23CurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: Route23SetVictoryRoadBoulders
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # 	ret z

        # 	ResetEvents EVENT_VICTORY_ROAD_2_BOULDER_ON_SWITCH1, EVENT_VICTORY_ROAD_2_BOULDER_ON_SWITCH2

        # 	ResetEvents EVENT_VICTORY_ROAD_3_BOULDER_ON_SWITCH1, EVENT_VICTORY_ROAD_3_BOULDER_ON_SWITCH2

        self.A = HS_VICTORY_ROAD_3F_BOULDER
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = HS_VICTORY_ROAD_2F_BOULDER
        # 	ld [wMissableObjectIndex], a

        # 	predef_jump HideObject

        # 

        # LABEL: Route23_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route23DefaultScript,        SCRIPT_ROUTE23_DEFAULT

        # 	dw_const Route23PlayerMovingScript,   SCRIPT_ROUTE23_PLAYER_MOVING

        # 	dw_const Route23ResetToDefaultScript, SCRIPT_ROUTE23_RESET_TO_DEFAULT

        # 

        # LABEL: Route23DefaultScript
        self.HL = Route23GuardsYCoords
        self.A = [wYCoord]
        self.B = self.A
        self.E = 0x0
        # 	EventFlagBit c, EVENT_PASSED_EARTHBADGE_CHECK + 1, EVENT_PASSED_CASCADEBADGE_CHECK

        # .loop

        self.A = [hli]
        # Compare A with -1
        # 	ret z

        self.E = (self.E + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Compare A with b
        # Jump to nz, .loop
        # Compare A with 35
        # Jump to nz, .not_past_victory_road
        self.A = [wXCoord]
        # Compare A with 14
        # 	ret nc

        # .not_past_victory_road

        self.A = self.E
        # 	ldh [hSpriteIndex], a

        self.A = self.C
        # 	ld [wWhichBadge], a

        self.B = FLAG_TEST
        # 	EventFlagAddress hl, EVENT_PASSED_CASCADEBADGE_CHECK

        # 	predef FlagActionPredef

        self.A = self.C
        self.A = self.A & self.A
        # 	ret nz

        # self.Route23CopyBadgeTextScript()
        # self.DisplayTextID()
        self.A = 0
        # 	ldh [hJoyHeld], a

        return
        # 

        # LABEL: Route23GuardsYCoords
        # 	db 35

        # 	db 56

        # 	db 85

        # 	db 96

        # 	db 105

        # 	db 119

        # 	db 136

        # 	db -1 ; end

        # 

        # LABEL: Route23CopyBadgeTextScript
        self.HL = BadgeTextPointers
        self.A = [wWhichBadge]
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = wNameBuffer
        # .copyTextLoop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Compare A with "@"
        # Jump to nz, .copyTextLoop
        return
        # 

        # LABEL: BadgeTextPointers
        # 	dw CascadeBadgeText

        # 	dw ThunderBadgeText

        # 	dw RainbowBadgeText

        # 	dw SoulBadgeText

        # 	dw MarshBadgeText

        # 	dw VolcanoBadgeText

        # 	dw EarthBadgeText

        # 

        # LABEL: EarthBadgeText
        # 	db "EARTHBADGE@"

        # 

        # LABEL: VolcanoBadgeText
        # 	db "VOLCANOBADGE@"

        # 

        # LABEL: MarshBadgeText
        # 	db "MARSHBADGE@"

        # 

        # LABEL: SoulBadgeText
        # 	db "SOULBADGE@"

        # 

        # LABEL: RainbowBadgeText
        # 	db "RAINBOWBADGE@"

        # 

        # LABEL: ThunderBadgeText
        # 	db "THUNDERBADGE@"

        # 

        # LABEL: CascadeBadgeText
        # 	db "CASCADEBADGE@"

        # 

        # LABEL: Route23MovePlayerDownScript
        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = PAD_DOWN
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0
        # 	ld [wSpritePlayerStateData1FacingDirection], a

        # 	ld [wJoyIgnore], a

        # Jump to StartSimulatingJoypadStates
        # 

        # LABEL: Route23PlayerMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # LABEL: Route23ResetToDefaultScript
        self.A = SCRIPT_ROUTE23_DEFAULT
        # 	ld [wRoute23CurScript], a

        return
        # 

        # LABEL: Route23_TextPointers
        # 	def_text_pointers

        # 	dw_const Route23Guard1Text,              TEXT_ROUTE23_GUARD1

        # 	dw_const Route23Guard2Text,              TEXT_ROUTE23_GUARD2

        # 	dw_const Route23Swimmer1Text,            TEXT_ROUTE23_SWIMMER1

        # 	dw_const Route23Swimmer2Text,            TEXT_ROUTE23_SWIMMER2

        # 	dw_const Route23Guard3Text,              TEXT_ROUTE23_GUARD3

        # 	dw_const Route23Guard4Text,              TEXT_ROUTE23_GUARD4

        # 	dw_const Route23Guard5Text,              TEXT_ROUTE23_GUARD5

        # 	dw_const Route23VictoryRoadGateSignText, TEXT_ROUTE23_VICTORY_ROAD_GATE_SIGN

        # 

        # LABEL: Route23Guard1Text
        # 	text_asm

        # 	EventFlagBit a, EVENT_PASSED_EARTHBADGE_CHECK, EVENT_PASSED_CASCADEBADGE_CHECK

        # self.Route23CheckForBadgeScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route23Guard2Text
        # 	text_asm

        # 	EventFlagBit a, EVENT_PASSED_VOLCANOBADGE_CHECK, EVENT_PASSED_CASCADEBADGE_CHECK

        # self.Route23CheckForBadgeScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route23Swimmer1Text
        # 	text_asm

        # 	EventFlagBit a, EVENT_PASSED_MARSHBADGE_CHECK, EVENT_PASSED_CASCADEBADGE_CHECK

        # self.Route23CheckForBadgeScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route23Swimmer2Text
        # 	text_asm

        # 	EventFlagBit a, EVENT_PASSED_SOULBADGE_CHECK, EVENT_PASSED_CASCADEBADGE_CHECK

        # self.Route23CheckForBadgeScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route23Guard3Text
        # 	text_asm

        # 	EventFlagBit a, EVENT_PASSED_RAINBOWBADGE_CHECK, EVENT_PASSED_CASCADEBADGE_CHECK

        # self.Route23CheckForBadgeScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route23Guard4Text
        # 	text_asm

        # 	EventFlagBit a, EVENT_PASSED_THUNDERBADGE_CHECK, EVENT_PASSED_CASCADEBADGE_CHECK

        # self.Route23CheckForBadgeScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route23Guard5Text
        # 	text_asm

        # 	EventFlagBit a, EVENT_PASSED_CASCADEBADGE_CHECK

        # self.Route23CheckForBadgeScript()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route23CheckForBadgeScript
        # 	ld [wWhichBadge], a

        # self.Route23CopyBadgeTextScript()
        self.A = [wWhichBadge]
        self.A = (self.A + 1) & 0xFF
        self.C = self.A
        self.B = FLAG_TEST
        self.HL = wObtainedBadges
        # 	predef FlagActionPredef

        self.A = self.C
        self.A = self.A & self.A
        # Jump to nz, .have_badge
        self.HL = Route23YouDontHaveTheBadgeYetText
        # self.PrintText()
        # self.Route23MovePlayerDownScript()
        self.A = SCRIPT_ROUTE23_PLAYER_MOVING
        # 	ld [wRoute23CurScript], a

        return
        # .have_badge

        self.HL = Route23OhThatIsTheBadgeText
        # self.PrintText()
        self.A = [wWhichBadge]
        self.C = self.A
        self.B = FLAG_SET
        # 	EventFlagAddress hl, EVENT_PASSED_CASCADEBADGE_CHECK

        # 	predef FlagActionPredef

        self.A = SCRIPT_ROUTE23_RESET_TO_DEFAULT
        # 	ld [wRoute23CurScript], a

        return
        # 

        # LABEL: Route23PrintOhThatsTheBadgeTextScript
        self.HL = Route23OhThatIsTheBadgeText
        # Jump to PrintText
        # 

        # LABEL: Route23YouDontHaveTheBadgeYetText
        # 	text_far _Route23YouDontHaveTheBadgeYetText

        # 	text_asm

        self.A = SFX_DENIED
        # self.PlaySoundWaitForCurrent()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route23OhThatIsTheBadgeText
        # 	text_far _Route23OhThatIsTheBadgeText

        # 	sound_get_item_1

        # 	text_far _Route23GoRightAheadText

        # 	text_end

        # 

        # LABEL: Route23VictoryRoadGateSignText
        # 	text_far _Route23VictoryRoadGateSignText

        # 	text_end


