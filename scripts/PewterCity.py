class Z80_scripts_PewterCity:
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
        # LABEL: PewterCity_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = PewterCity_ScriptPointers
        self.A = [wPewterCityCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: PewterCity_ScriptPointers
        # 	def_script_pointers

        # 	dw_const PewterCityDefaultScript,                     SCRIPT_PEWTERCITY_DEFAULT

        # 	dw_const PewterCitySuperNerd1ShowsPlayerMuseumScript, SCRIPT_PEWTERCITY_SUPER_NERD1_SHOWS_PLAYER_MUSEUM

        # 	dw_const PewterCityHideSuperNerd1Script,              SCRIPT_PEWTERCITY_HIDE_SUPER_NERD1

        # 	dw_const PewterCityResetSuperNerd1Script,             SCRIPT_PEWTERCITY_RESET_SUPER_NERD1

        # 	dw_const PewterCityYoungsterShowsPlayerGymScript,     SCRIPT_PEWTERCITY_YOUNGSTER_SHOWS_PLAYER_GYM

        # 	dw_const PewterCityHideYoungsterScript,               SCRIPT_PEWTERCITY_HIDE_YOUNGSTER

        # 	dw_const PewterCityResetYoungsterScript,              SCRIPT_PEWTERCITY_RESET_YOUNGSTER

        # 

        # LABEL: PewterCityDefaultScript
        self.A = 0
        # 	ld [wMuseum1FCurScript], a

        # 	ResetEvent EVENT_BOUGHT_MUSEUM_TICKET

        # self.PewterCityCheckPlayerLeavingEastScript()
        return
        # 

        # LABEL: PewterCityCheckPlayerLeavingEastScript
        # 	CheckEvent EVENT_BEAT_BROCK

        # 	ret nz

        # IF DEF(_DEBUG)

        # self.DebugPressedOrHeldB()
        # 	ret nz

        # ENDC

        self.HL = PewterCityPlayerLeavingEastCoords
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = TEXT_PEWTERCITY_YOUNGSTER
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: PewterCityPlayerLeavingEastCoords
        # 	dbmapcoord 35, 17

        # 	dbmapcoord 36, 17

        # 	dbmapcoord 37, 18

        # 	dbmapcoord 37, 19

        # 	db -1 ; end

        # 

        # LABEL: PewterCitySuperNerd1ShowsPlayerMuseumScript
        self.A = [wNPCMovementScriptPointerTableNum]
        self.A = self.A & self.A
        # 	ret nz

        self.A = PEWTERCITY_SUPER_NERD1
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_UP
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = ($3 << 4) | SPRITE_FACING_UP
        # 	ldh [hSpriteImageIndex], a

        # self.SetSpriteImageIndexAfterSettingFacingDirection()
        # self.PlayDefaultMusic()
        self.HL = wMiscFlags
        # 	set BIT_NO_SPRITE_UPDATES, [hl]

        self.A = TEXT_PEWTERCITY_SUPER_NERD1_ITS_RIGHT_HERE
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0x3c
        # 	ldh [hSpriteScreenYCoord], a

        self.A = 0x30
        # 	ldh [hSpriteScreenXCoord], a

        self.A = 12
        # 	ldh [hSpriteMapYCoord], a

        self.A = 17
        # 	ldh [hSpriteMapXCoord], a

        self.A = PEWTERCITY_SUPER_NERD1
        # 	ld [wSpriteIndex], a

        # self.SetSpritePosition1()
        self.A = PEWTERCITY_SUPER_NERD1
        # 	ldh [hSpriteIndex], a

        self.DE = MovementData_PewterMuseumGuyExit
        # self.MoveSprite()
        self.A = SCRIPT_PEWTERCITY_HIDE_SUPER_NERD1
        # 	ld [wPewterCityCurScript], a

        return
        # 

        # LABEL: MovementData_PewterMuseumGuyExit
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: PewterCityHideSuperNerd1Script
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = HS_MUSEUM_GUY
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = SCRIPT_PEWTERCITY_RESET_SUPER_NERD1
        # 	ld [wPewterCityCurScript], a

        return
        # 

        # LABEL: PewterCityResetSuperNerd1Script
        self.A = PEWTERCITY_SUPER_NERD1
        # 	ld [wSpriteIndex], a

        # self.SetSpritePosition2()
        self.A = HS_MUSEUM_GUY
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_PEWTERCITY_DEFAULT
        # 	ld [wPewterCityCurScript], a

        return
        # 

        # LABEL: PewterCityYoungsterShowsPlayerGymScript
        self.A = [wNPCMovementScriptPointerTableNum]
        self.A = self.A & self.A
        # 	ret nz

        self.A = PEWTERCITY_YOUNGSTER
        # 	ldh [hSpriteIndex], a

        self.A = SPRITE_FACING_LEFT
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = ($1 << 4) | SPRITE_FACING_LEFT
        # 	ldh [hSpriteImageIndex], a

        # self.SetSpriteImageIndexAfterSettingFacingDirection()
        # self.PlayDefaultMusic()
        self.HL = wMiscFlags
        # 	set BIT_NO_SPRITE_UPDATES, [hl]

        self.A = TEXT_PEWTERCITY_YOUNGSTER_GO_TAKE_ON_BROCK
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0x3c
        # 	ldh [hSpriteScreenYCoord], a

        self.A = 0x40  #  BUG: should load $50, using $40 causes sprite misalignment
        # 	ldh [hSpriteScreenXCoord], a

        self.A = 22
        # 	ldh [hSpriteMapYCoord], a

        self.A = 16
        # 	ldh [hSpriteMapXCoord], a

        self.A = PEWTERCITY_YOUNGSTER
        # 	ld [wSpriteIndex], a

        # self.SetSpritePosition1()
        self.A = PEWTERCITY_YOUNGSTER
        # 	ldh [hSpriteIndex], a

        self.DE = MovementData_PewterGymGuyExit
        # self.MoveSprite()
        self.A = SCRIPT_PEWTERCITY_HIDE_YOUNGSTER
        # 	ld [wPewterCityCurScript], a

        return
        # 

        # LABEL: MovementData_PewterGymGuyExit
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db -1 ; end

        # 

        # LABEL: PewterCityHideYoungsterScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = HS_GYM_GUY
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = SCRIPT_PEWTERCITY_RESET_YOUNGSTER
        # 	ld [wPewterCityCurScript], a

        return
        # 

        # LABEL: PewterCityResetYoungsterScript
        self.A = PEWTERCITY_YOUNGSTER
        # 	ld [wSpriteIndex], a

        # self.SetSpritePosition2()
        self.A = HS_GYM_GUY
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_PEWTERCITY_DEFAULT
        # 	ld [wPewterCityCurScript], a

        return
        # 

        # LABEL: PewterCity_TextPointers
        # 	def_text_pointers

        # 	dw_const PewterCityCooltrainerFText,           TEXT_PEWTERCITY_COOLTRAINER_F

        # 	dw_const PewterCityCooltrainerMText,           TEXT_PEWTERCITY_COOLTRAINER_M

        # 	dw_const PewterCitySuperNerd1Text,             TEXT_PEWTERCITY_SUPER_NERD1

        # 	dw_const PewterCitySuperNerd2Text,             TEXT_PEWTERCITY_SUPER_NERD2

        # 	dw_const PewterCityYoungsterText,              TEXT_PEWTERCITY_YOUNGSTER

        # 	dw_const PewterCityTrainerTipsText,            TEXT_PEWTERCITY_TRAINER_TIPS

        # 	dw_const PewterCityPoliceNoticeSignText,       TEXT_PEWTERCITY_POLICE_NOTICE_SIGN

        # 	dw_const MartSignText,                         TEXT_PEWTERCITY_MART_SIGN

        # 	dw_const PokeCenterSignText,                   TEXT_PEWTERCITY_POKECENTER_SIGN

        # 	dw_const PewterCityMuseumSignText,             TEXT_PEWTERCITY_MUSEUM_SIGN

        # 	dw_const PewterCityGymSignText,                TEXT_PEWTERCITY_GYM_SIGN

        # 	dw_const PewterCitySignText,                   TEXT_PEWTERCITY_SIGN

        # 	dw_const PewterCitySuperNerd1ItsRightHereText, TEXT_PEWTERCITY_SUPER_NERD1_ITS_RIGHT_HERE

        # 	dw_const PewterCityYoungsterGoTakeOnBrockText, TEXT_PEWTERCITY_YOUNGSTER_GO_TAKE_ON_BROCK

        # 

        # LABEL: PewterCityCooltrainerFText
        # 	text_far _PewterCityCooltrainerFText

        # 	text_end

        # 

        # LABEL: PewterCityCooltrainerMText
        # 	text_far _PewterCityCooltrainerMText

        # 	text_end

        # 

        # LABEL: PewterCitySuperNerd1Text
        # 	text_asm

        self.HL = .DidYouCheckOutMuseumText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .playerDidNotGoIntoMuseum
        self.HL = .WerentThoseFossilsAmazingText
        # self.PrintText()
        # Jump to .done
        # .playerDidNotGoIntoMuseum

        self.HL = .YouHaveToGoText
        # self.PrintText()
        self.A = 0
        # 	ldh [hJoyPressed], a

        # 	ldh [hJoyHeld], a

        # 	ld [wNPCMovementScriptFunctionNum], a

        self.A = 0x2
        # 	ld [wNPCMovementScriptPointerTableNum], a

        # 	ldh a, [hLoadedROMBank]

        # 	ld [wNPCMovementScriptBank], a

        self.A = PEWTERCITY_SUPER_NERD1
        # 	ld [wSpriteIndex], a

        # self.GetSpritePosition2()
        self.A = SCRIPT_PEWTERCITY_SUPER_NERD1_SHOWS_PLAYER_MUSEUM
        # 	ld [wPewterCityCurScript], a

        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .DidYouCheckOutMuseumText
        # 	text_far _PewterCitySuperNerd1DidYouCheckOutMuseumText

        # 	text_end

        # 

        # LABEL: .WerentThoseFossilsAmazingText
        # 	text_far _PewterCitySuperNerd1WerentThoseFossilsAmazingText

        # 	text_end

        # 

        # LABEL: .YouHaveToGoText
        # 	text_far _PewterCitySuperNerd1YouHaveToGoText

        # 	text_end

        # 

        # LABEL: PewterCitySuperNerd1ItsRightHereText
        # 	text_far _PewterCitySuperNerd1ItsRightHereText

        # 	text_end

        # 

        # LABEL: PewterCitySuperNerd2Text
        # 	text_asm

        self.HL = .DoYouKnowWhatImDoingText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        # Compare A with $0
        # Jump to nz, .playerDoesNotKnow
        self.HL = .ThatsRightText
        # self.PrintText()
        # Jump to .done
        # .playerDoesNotKnow

        self.HL = .ImSprayingRepelText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .DoYouKnowWhatImDoingText
        # 	text_far _PewterCitySuperNerd2DoYouKnowWhatImDoingText

        # 	text_end

        # 

        # LABEL: .ThatsRightText
        # 	text_far _PewterCitySuperNerd2ThatsRightText

        # 	text_end

        # 

        # LABEL: .ImSprayingRepelText
        # 	text_far _PewterCitySuperNerd2ImSprayingRepelText

        # 	text_end

        # 

        # LABEL: PewterCityYoungsterText
        # 	text_asm

        self.HL = .YoureATrainerFollowMeText
        # self.PrintText()
        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	ld [wNPCMovementScriptFunctionNum], a

        self.A = 0x3
        # 	ld [wNPCMovementScriptPointerTableNum], a

        # 	ldh a, [hLoadedROMBank]

        # 	ld [wNPCMovementScriptBank], a

        self.A = PEWTERCITY_YOUNGSTER
        # 	ld [wSpriteIndex], a

        # self.GetSpritePosition2()
        self.A = SCRIPT_PEWTERCITY_YOUNGSTER_SHOWS_PLAYER_GYM
        # 	ld [wPewterCityCurScript], a

        # Jump to TextScriptEnd
        # 

        # LABEL: .YoureATrainerFollowMeText
        # 	text_far _PewterCityYoungsterYoureATrainerFollowMeText

        # 	text_end

        # 

        # LABEL: PewterCityYoungsterGoTakeOnBrockText
        # 	text_far _PewterCityYoungsterGoTakeOnBrockText

        # 	text_end

        # 

        # LABEL: PewterCityTrainerTipsText
        # 	text_far _PewterCityTrainerTipsText

        # 	text_end

        # 

        # LABEL: PewterCityPoliceNoticeSignText
        # 	text_far _PewterCityPoliceNoticeSignText

        # 	text_end

        # 

        # LABEL: PewterCityMuseumSignText
        # 	text_far _PewterCityMuseumSignText

        # 	text_end

        # 

        # LABEL: PewterCityGymSignText
        # 	text_far _PewterCityGymSignText

        # 	text_end

        # 

        # LABEL: PewterCitySignText
        # 	text_far _PewterCitySignText

        # 	text_end


