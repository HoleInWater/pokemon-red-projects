class Z80_scripts_VermilionCity:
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
        # LABEL: VermilionCity_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # Stack operation: push hl
        # self.nz, VermilionCityLeftSSAnneCallbackScript()
        # Stack operation: pop hl
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # self.nz, .setFirstLockTrashCanIndex()
        self.HL = VermilionCity_ScriptPointers
        self.A = [wVermilionCityCurScript]
        # Jump to CallFunctionInTable
        # 

        # .setFirstLockTrashCanIndex

        # self.Random()
        # 	ldh a, [hRandomSub]

        self.A = self.A & $E
        # 	ld [wFirstLockTrashCanIndex], a

        return
        # 

        # LABEL: VermilionCityLeftSSAnneCallbackScript
        # 	CheckEventHL EVENT_SS_ANNE_LEFT

        # 	ret z

        # 	CheckEventReuseHL EVENT_WALKED_PAST_GUARD_AFTER_SS_ANNE_LEFT

        # 	SetEventReuseHL EVENT_WALKED_PAST_GUARD_AFTER_SS_ANNE_LEFT

        # 	ret nz

        self.A = SCRIPT_VERMILIONCITY_PLAYER_EXIT_SHIP
        # 	ld [wVermilionCityCurScript], a

        return
        # 

        # LABEL: VermilionCity_ScriptPointers
        # 	def_script_pointers

        # 	dw_const VermilionCityDefaultScript,             SCRIPT_VERMILIONCITY_DEFAULT

        # 	dw_const VermilionCityPlayerMovingUp1Script,     SCRIPT_VERMILIONCITY_PLAYER_MOVING_UP1

        # 	dw_const VermilionCityPlayerExitShipScript,      SCRIPT_VERMILIONCITY_PLAYER_EXIT_SHIP

        # 	dw_const VermilionCityPlayerMovingUp2Script,     SCRIPT_VERMILIONCITY_PLAYER_MOVING_UP2

        # 	dw_const VermilionCityPlayerAllowedToPassScript, SCRIPT_VERMILIONCITY_PLAYER_ALLOWED_TO_PASS

        # 

        # LABEL: VermilionCityDefaultScript
        self.A = [wSpritePlayerStateData1FacingDirection]
        self.A = self.A & self.A  #  cp SPRITE_FACING_DOWN
        # 	ret nz

        self.HL = SSAnneTicketCheckCoords
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	ld [wSavedCoordIndex], a ; unnecessary

        self.A = TEXT_VERMILIONCITY_SAILOR1
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	CheckEvent EVENT_SS_ANNE_LEFT

        # Jump to nz, .ship_departed
        self.B = S_S_TICKET
        # 	predef GetQuantityOfItemInBag

        self.A = self.B
        self.A = self.A & self.A
        # 	ret nz

        # .ship_departed

        self.A = PAD_UP
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_VERMILIONCITY_PLAYER_MOVING_UP1
        # 	ld [wVermilionCityCurScript], a

        return
        # 

        # LABEL: SSAnneTicketCheckCoords
        # 	dbmapcoord 18, 30

        # 	db -1 ; end

        # 

        # LABEL: VermilionCityPlayerAllowedToPassScript
        self.HL = SSAnneTicketCheckCoords
        # self.ArePlayerCoordsInArray()
        # 	ret c

        self.A = SCRIPT_VERMILIONCITY_DEFAULT
        # 	ld [wVermilionCityCurScript], a

        return
        # 

        # LABEL: VermilionCityPlayerExitShipScript
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = PAD_UP
        # 	ld [wSimulatedJoypadStatesEnd], a

        # 	ld [wSimulatedJoypadStatesEnd + 1], a

        self.A = 2
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_VERMILIONCITY_PLAYER_MOVING_UP2
        # 	ld [wVermilionCityCurScript], a

        return
        # 

        # LABEL: VermilionCityPlayerMovingUp2Script
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ldh [hJoyHeld], a

        self.A = SCRIPT_VERMILIONCITY_DEFAULT
        # 	ld [wVermilionCityCurScript], a

        return
        # 

        # LABEL: VermilionCityPlayerMovingUp1Script
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        self.C = 10
        # self.DelayFrames()
        self.A = SCRIPT_VERMILIONCITY_DEFAULT
        # 	ld [wVermilionCityCurScript], a

        return
        # 

        # LABEL: VermilionCity_TextPointers
        # 	def_text_pointers

        # 	dw_const VermilionCityBeautyText,             TEXT_VERMILIONCITY_BEAUTY

        # 	dw_const VermilionCityGambler1Text,           TEXT_VERMILIONCITY_GAMBLER1

        # 	dw_const VermilionCitySailor1Text,            TEXT_VERMILIONCITY_SAILOR1

        # 	dw_const VermilionCityGambler2Text,           TEXT_VERMILIONCITY_GAMBLER2

        # 	dw_const VermilionCityMachopText,             TEXT_VERMILIONCITY_MACHOP

        # 	dw_const VermilionCitySailor2Text,            TEXT_VERMILIONCITY_SAILOR2

        # 	dw_const VermilionCitySignText,               TEXT_VERMILIONCITY_SIGN

        # 	dw_const VermilionCityNoticeSignText,         TEXT_VERMILIONCITY_NOTICE_SIGN

        # 	dw_const MartSignText,                        TEXT_VERMILIONCITY_MART_SIGN

        # 	dw_const PokeCenterSignText,                  TEXT_VERMILIONCITY_POKECENTER_SIGN

        # 	dw_const VermilionCityPokemonFanClubSignText, TEXT_VERMILIONCITY_POKEMON_FAN_CLUB_SIGN

        # 	dw_const VermilionCityGymSignText,            TEXT_VERMILIONCITY_GYM_SIGN

        # 	dw_const VermilionCityHarborSignText,         TEXT_VERMILIONCITY_HARBOR_SIGN

        # 

        # LABEL: VermilionCityBeautyText
        # 	text_far _VermilionCityBeautyText

        # 	text_end

        # 

        # LABEL: VermilionCityGambler1Text
        # 	text_asm

        # 	CheckEvent EVENT_SS_ANNE_LEFT

        # Jump to nz, .ship_departed
        self.HL = .DidYouSeeText
        # self.PrintText()
        # Jump to .text_script_end
        # .ship_departed

        self.HL = .SSAnneDepartedText
        # self.PrintText()
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .DidYouSeeText
        # 	text_far _VermilionCityGambler1DidYouSeeText

        # 	text_end

        # 

        # LABEL: .SSAnneDepartedText
        # 	text_far _VermilionCityGambler1SSAnneDepartedText

        # 	text_end

        # 

        # LABEL: VermilionCitySailor1Text
        # 	text_asm

        # 	CheckEvent EVENT_SS_ANNE_LEFT

        # Jump to nz, .ship_departed
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_RIGHT
        # Jump to z, .greet_player
        self.HL = .inFrontOfOrBehindGuardCoords
        # self.ArePlayerCoordsInArray()
        # Jump to nc, .greet_player_and_check_ticket
        # .greet_player

        self.HL = .WelcomeToSSAnneText
        # self.PrintText()
        # Jump to .end
        # .greet_player_and_check_ticket

        self.HL = .DoYouHaveATicketText
        # self.PrintText()
        self.B = S_S_TICKET
        # 	predef GetQuantityOfItemInBag

        self.A = self.B
        self.A = self.A & self.A
        # Jump to nz, .player_has_ticket
        self.HL = .YouNeedATicketText
        # self.PrintText()
        # Jump to .end
        # .player_has_ticket

        self.HL = .FlashedTicketText
        # self.PrintText()
        self.A = SCRIPT_VERMILIONCITY_PLAYER_ALLOWED_TO_PASS
        # 	ld [wVermilionCityCurScript], a

        # Jump to .end
        # .ship_departed

        self.HL = .ShipSetSailText
        # self.PrintText()
        # .end

        # Jump to TextScriptEnd
        # 

        # .inFrontOfOrBehindGuardCoords

        # 	dbmapcoord 19, 29 ; in front of guard

        # 	dbmapcoord 19, 31 ; behind guard

        # 	db -1 ; end

        # 

        # LABEL: .WelcomeToSSAnneText
        # 	text_far _VermilionCitySailor1WelcomeToSSAnneText

        # 	text_end

        # 

        # LABEL: .DoYouHaveATicketText
        # 	text_far _VermilionCitySailor1DoYouHaveATicketText

        # 	text_end

        # 

        # LABEL: .FlashedTicketText
        # 	text_far _VermilionCitySailor1FlashedTicketText

        # 	text_end

        # 

        # LABEL: .YouNeedATicketText
        # 	text_far _VermilionCitySailor1YouNeedATicketText

        # 	text_end

        # 

        # LABEL: .ShipSetSailText
        # 	text_far _VermilionCitySailor1ShipSetSailText

        # 	text_end

        # 

        # LABEL: VermilionCityGambler2Text
        # 	text_far _VermilionCityGambler2Text

        # 	text_end

        # 

        # LABEL: VermilionCityMachopText
        # 	text_far _VermilionCityMachopText

        # 	text_asm

        self.A = MACHOP
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        self.HL = .StompingTheLandFlatText
        return
        # 

        # LABEL: .StompingTheLandFlatText
        # 	text_far _VermilionCityMachopStompingTheLandFlatText

        # 	text_end

        # 

        # LABEL: VermilionCitySailor2Text
        # 	text_far _VermilionCitySailor2Text

        # 	text_end

        # 

        # LABEL: VermilionCitySignText
        # 	text_far _VermilionCitySignText

        # 	text_end

        # 

        # LABEL: VermilionCityNoticeSignText
        # 	text_far _VermilionCityNoticeSignText

        # 	text_end

        # 

        # LABEL: VermilionCityPokemonFanClubSignText
        # 	text_far _VermilionCityPokemonFanClubSignText

        # 	text_end

        # 

        # LABEL: VermilionCityGymSignText
        # 	text_far _VermilionCityGymSignText

        # 	text_end

        # 

        # LABEL: VermilionCityHarborSignText
        # 	text_far _VermilionCityHarborSignText

        # 	text_end


