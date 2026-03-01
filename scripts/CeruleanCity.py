class Z80_scripts_CeruleanCity:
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
        # LABEL: CeruleanCity_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = CeruleanCity_ScriptPointers
        self.A = [wCeruleanCityCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: CeruleanCityClearScripts
        self.A = 0  #  SCRIPT_CERULEANCITY_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wCeruleanCityCurScript], a

        self.A = HS_CERULEAN_RIVAL
        # 	ld [wMissableObjectIndex], a

        # 	predef_jump HideObject

        # 

        # LABEL: CeruleanCity_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CeruleanCityDefaultScript,        SCRIPT_CERULEANCITY_DEFAULT

        # 	dw_const CeruleanCityRivalBattleScript,    SCRIPT_CERULEANCITY_RIVAL_BATTLE

        # 	dw_const CeruleanCityRivalDefeatedScript,  SCRIPT_CERULEANCITY_RIVAL_DEFEATED

        # 	dw_const CeruleanCityRivalCleanupScript,   SCRIPT_CERULEANCITY_RIVAL_CLEANUP

        # 	dw_const CeruleanCityRocketDefeatedScript, SCRIPT_CERULEANCITY_ROCKET_DEFEATED

        # 

        # LABEL: CeruleanCityRocketDefeatedScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, CeruleanCityClearScripts
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	SetEvent EVENT_BEAT_CERULEAN_ROCKET_THIEF

        self.A = TEXT_CERULEANCITY_ROCKET
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0  #  SCRIPT_CERULEANCITY_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wCeruleanCityCurScript], a

        return
        # 

        # LABEL: CeruleanCityDefaultScript
        # IF DEF(_DEBUG)

        # self.DebugPressedOrHeldB()
        # 	ret nz

        # ENDC

        # 	CheckEvent EVENT_BEAT_CERULEAN_ROCKET_THIEF

        # Jump to nz, .skipRocketThiefEncounter
        self.HL = CeruleanCityCoords1
        # self.ArePlayerCoordsInArray()
        # Jump to nc, .skipRocketThiefEncounter
        self.A = [wCoordIndex]
        # Compare A with $1
        self.A = PLAYER_DIR_UP
        self.B = SPRITE_FACING_DOWN
        # Jump to nz, .playerBelowRocketThief
        self.A = PLAYER_DIR_DOWN
        self.B = SPRITE_FACING_UP
        # .playerBelowRocketThief

        # 	ld [wPlayerMovingDirection], a

        self.A = self.B
        # 	ld [wSprite02StateData1FacingDirection], a

        # self.Delay3()
        self.A = TEXT_CERULEANCITY_ROCKET
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # .skipRocketThiefEncounter

        # 	CheckEvent EVENT_BEAT_CERULEAN_RIVAL

        # 	ret nz

        self.HL = CeruleanCityCoords2
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = [wWalkBikeSurfState]
        self.A = self.A & self.A
        # Jump to z, .walking
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # .walking

        self.C = BANK(Music_MeetRival)
        self.A = MUSIC_MEET_RIVAL
        # self.PlayMusic()
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = [wXCoord]
        # Compare A with 20  #  is the player standing on the right side of the bridge?
        # Jump to z, .playerOnRightSideOfBridge
        self.A = CERULEANCITY_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = SPRITESTATEDATA2_MAPX
        # 	ldh [hSpriteDataOffset], a

        # self.GetPointerWithinSpriteStateData2()
        # 	ld [hl], 25

        # .playerOnRightSideOfBridge

        self.A = HS_CERULEAN_RIVAL
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        self.DE = CeruleanCityMovement1
        self.A = CERULEANCITY_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = SCRIPT_CERULEANCITY_RIVAL_BATTLE
        # 	ld [wCeruleanCityCurScript], a

        return
        # 

        # LABEL: CeruleanCityCoords1
        # 	dbmapcoord 30,  7

        # 	dbmapcoord 30,  9

        # 	db -1 ; end

        # 

        # LABEL: CeruleanCityCoords2
        # 	dbmapcoord 20,  6

        # 	dbmapcoord 21,  6

        # 	db -1 ; end

        # 

        # LABEL: CeruleanCityMovement1
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: CeruleanCityFaceRivalScript
        self.A = CERULEANCITY_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = 0  #  SPRITE_FACING_DOWN
        # 	ldh [hSpriteFacingDirection], a

        # Jump to SetSpriteFacingDirectionAndDelay  #  face object
        # 

        # LABEL: CeruleanCityRivalBattleScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = TEXT_CERULEANCITY_RIVAL
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = CeruleanCityRivalDefeatedText
        self.DE = CeruleanCityRivalVictoryText
        # self.SaveEndBattleTextPointers()
        self.A = OPP_RIVAL1
        # 	ld [wCurOpponent], a

        # 

        # 	; select which team to use during the encounter

        self.A = [wRivalStarter]
        # Compare A with STARTER2
        # Jump to nz, .NotSquirtle
        self.A = 0x7
        # Jump to .done
        # .NotSquirtle

        # Compare A with STARTER3
        # Jump to nz, .Charmander
        self.A = 0x8
        # Jump to .done
        # .Charmander

        self.A = 0x9
        # .done

        # 	ld [wTrainerNo], a

        # 

        self.A = 0
        # 	ldh [hJoyHeld], a

        # self.CeruleanCityFaceRivalScript()
        self.A = SCRIPT_CERULEANCITY_RIVAL_DEFEATED
        # 	ld [wCeruleanCityCurScript], a

        return
        # 

        # LABEL: CeruleanCityRivalDefeatedScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, CeruleanCityClearScripts
        # self.CeruleanCityFaceRivalScript()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	SetEvent EVENT_BEAT_CERULEAN_RIVAL

        self.A = TEXT_CERULEANCITY_RIVAL
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # 	farcall Music_RivalAlternateStart

        self.A = CERULEANCITY_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.A = [wXCoord]
        # Compare A with 20  #  is the player standing on the right side of the bridge?
        # Jump to nz, .playerOnRightSideOfBridge
        self.DE = CeruleanCityMovement4
        # Jump to .skip
        # .playerOnRightSideOfBridge

        self.DE = CeruleanCityMovement3
        # .skip

        self.A = CERULEANCITY_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = SCRIPT_CERULEANCITY_RIVAL_CLEANUP
        # 	ld [wCeruleanCityCurScript], a

        return
        # 

        # LABEL: CeruleanCityMovement3
        # 	db NPC_MOVEMENT_LEFT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: CeruleanCityMovement4
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: CeruleanCityRivalCleanupScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = HS_CERULEAN_RIVAL
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = 0
        # 	ld [wJoyIgnore], a

        # self.PlayDefaultMusic()
        self.A = SCRIPT_CERULEANCITY_DEFAULT
        # 	ld [wCeruleanCityCurScript], a

        return
        # 

        # LABEL: CeruleanCity_TextPointers
        # 	def_text_pointers

        # 	dw_const CeruleanCityRivalText,         TEXT_CERULEANCITY_RIVAL

        # 	dw_const CeruleanCityRocketText,        TEXT_CERULEANCITY_ROCKET

        # 	dw_const CeruleanCityCooltrainerMText,  TEXT_CERULEANCITY_COOLTRAINER_M

        # 	dw_const CeruleanCitySuperNerd1Text,    TEXT_CERULEANCITY_SUPER_NERD1

        # 	dw_const CeruleanCitySuperNerd2Text,    TEXT_CERULEANCITY_SUPER_NERD2

        # 	dw_const CeruleanCityGuardText,         TEXT_CERULEANCITY_GUARD1

        # 	dw_const CeruleanCityCooltrainerF1Text, TEXT_CERULEANCITY_COOLTRAINER_F1

        # 	dw_const CeruleanCitySlowbroText,       TEXT_CERULEANCITY_SLOWBRO

        # 	dw_const CeruleanCityCooltrainerF2Text, TEXT_CERULEANCITY_COOLTRAINER_F2

        # 	dw_const CeruleanCitySuperNerd3Text,    TEXT_CERULEANCITY_SUPER_NERD3

        # 	dw_const CeruleanCityGuardText,         TEXT_CERULEANCITY_GUARD2

        # 	dw_const CeruleanCitySignText,          TEXT_CERULEANCITY_SIGN

        # 	dw_const CeruleanCityTrainerTipsText,   TEXT_CERULEANCITY_TRAINER_TIPS

        # 	dw_const MartSignText,                  TEXT_CERULEANCITY_MART_SIGN

        # 	dw_const PokeCenterSignText,            TEXT_CERULEANCITY_POKECENTER_SIGN

        # 	dw_const CeruleanCityBikeShopSign,      TEXT_CERULEANCITY_BIKESHOP_SIGN

        # 	dw_const CeruleanCityGymSign,           TEXT_CERULEANCITY_GYM_SIGN

        # 

        # LABEL: CeruleanCityRivalText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_CERULEAN_RIVAL

        # 	; do pre-battle text

        # Jump to z, .PreBattle
        # 	; or talk about bill

        self.HL = CeruleanCityRivalIWentToBillsText
        # self.PrintText()
        # Jump to .end
        # .PreBattle

        self.HL = .PreBattleText
        # self.PrintText()
        # .end

        # Jump to TextScriptEnd
        # 

        # LABEL: .PreBattleText
        # 	text_far _CeruleanCityRivalPreBattleText

        # 	text_end

        # 

        # LABEL: CeruleanCityRivalDefeatedText
        # 	text_far _CeruleanCityRivalDefeatedText

        # 	text_end

        # 

        # LABEL: CeruleanCityRivalVictoryText
        # 	text_far _CeruleanCityRivalVictoryText

        # 	text_end

        # 

        # LABEL: CeruleanCityRivalIWentToBillsText
        # 	text_far _CeruleanCityRivalIWentToBillsText

        # 	text_end

        # 

        # LABEL: CeruleanCityRocketText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_CERULEAN_ROCKET_THIEF

        # Jump to nz, .beatRocketThief
        self.HL = .Text
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = .IGiveUpText
        self.DE = .IGiveUpText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hTextID]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = SCRIPT_CERULEANCITY_ROCKET_DEFEATED
        # 	ld [wCeruleanCityCurScript], a

        # Jump to TextScriptEnd
        # .beatRocketThief

        self.HL = .IllReturnTheTMText
        # self.PrintText()
        # 	lb bc, TM_DIG, 1

        # self.GiveItem()
        # Jump to c, .Success
        self.HL = .TM28NoRoomText
        # self.PrintText()
        # Jump to .Done
        # .Success

        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = .ReceivedTM28Text
        # self.PrintText()
        # 	farcall CeruleanHideRocket

        # .Done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _CeruleanCityRocketText

        # 	text_end

        # 

        # LABEL: .ReceivedTM28Text
        # 	text_far _CeruleanCityRocketReceivedTM28Text

        # 	sound_get_item_1

        # 	text_far _CeruleanCityRocketIBetterGetMovingText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: .TM28NoRoomText
        # 	text_far _CeruleanCityRocketTM28NoRoomText

        # 	text_end

        # 

        # LABEL: .IGiveUpText
        # 	text_far _CeruleanCityRocketIGiveUpText

        # 	text_end

        # 

        # LABEL: .IllReturnTheTMText
        # 	text_far _CeruleanCityRocketIllReturnTheTMText

        # 	text_end

        # 

        # LABEL: CeruleanCityCooltrainerMText
        # 	text_far _CeruleanCityCooltrainerMText

        # 	text_end

        # 

        # LABEL: CeruleanCitySuperNerd1Text
        # 	text_far _CeruleanCitySuperNerd1Text

        # 	text_end

        # 

        # LABEL: CeruleanCitySuperNerd2Text
        # 	text_far _CeruleanCitySuperNerd2Text

        # 	text_end

        # 

        # LABEL: CeruleanCityGuardText
        # 	text_far _CeruleanCityGuardText

        # 	text_end

        # 

        # LABEL: CeruleanCityCooltrainerF1Text
        # 	text_asm

        # 	ldh a, [hRandomAdd]

        # Compare A with 180  #  76/256 chance of 1st dialogue
        # Jump to c, .notFirstText
        self.HL = .SlowbroUseSonicboomText
        # self.PrintText()
        # Jump to .end
        # .notFirstText

        # Compare A with 100  #  80/256 chance of 2nd dialogue
        # Jump to c, .notSecondText
        self.HL = .SlowbroPunchText
        # self.PrintText()
        # Jump to .end
        # .notSecondText

        # 	; 100/256 chance of 3rd dialogue

        self.HL = .SlowbroWithdrawText
        # self.PrintText()
        # .end

        # Jump to TextScriptEnd
        # 

        # LABEL: .SlowbroUseSonicboomText
        # 	text_far _CeruleanCityCooltrainerF1SlowbroUseSonicboomText

        # 	text_end

        # 

        # LABEL: .SlowbroPunchText
        # 	text_far _CeruleanCityCooltrainerF1SlowbroPunchText

        # 	text_end

        # 

        # LABEL: .SlowbroWithdrawText
        # 	text_far _CeruleanCityCooltrainerF1SlowbroWithdrawText

        # 	text_end

        # 

        # LABEL: CeruleanCitySlowbroText
        # 	text_asm

        # 	ldh a, [hRandomAdd]

        # Compare A with 180  #  76/256 chance of 1st dialogue
        # Jump to c, .notFirstText
        self.HL = .TookASnoozeText
        # self.PrintText()
        # Jump to .end
        # .notFirstText

        # Compare A with 120  #  60/256 chance of 2nd dialogue
        # Jump to c, .notSecondText
        self.HL = .IsLoafingAroundText
        # self.PrintText()
        # Jump to .end
        # .notSecondText

        # Compare A with 60  #  60/256 chance of 3rd dialogue
        # Jump to c, .notThirdText
        self.HL = .TurnedAwayText
        # self.PrintText()
        # Jump to .end
        # .notThirdText

        # 	; 60/256 chance of 4th dialogue

        self.HL = .IgnoredOrdersText
        # self.PrintText()
        # .end

        # Jump to TextScriptEnd
        # 

        # LABEL: .TookASnoozeText
        # 	text_far _CeruleanCitySlowbroTookASnoozeText

        # 	text_end

        # 

        # LABEL: .IsLoafingAroundText
        # 	text_far _CeruleanCitySlowbroIsLoafingAroundText

        # 	text_end

        # 

        # LABEL: .TurnedAwayText
        # 	text_far _CeruleanCitySlowbroTurnedAwayText

        # 	text_end

        # 

        # LABEL: .IgnoredOrdersText
        # 	text_far _CeruleanCitySlowbroIgnoredOrdersText

        # 	text_end

        # 

        # LABEL: CeruleanCityCooltrainerF2Text
        # 	text_far _CeruleanCityCooltrainerF2Text

        # 	text_end

        # 

        # LABEL: CeruleanCitySuperNerd3Text
        # 	text_far _CeruleanCitySuperNerd3Text

        # 	text_end

        # 

        # LABEL: CeruleanCitySignText
        # 	text_far _CeruleanCitySignText

        # 	text_end

        # 

        # LABEL: CeruleanCityTrainerTipsText
        # 	text_far _CeruleanCityTrainerTipsText

        # 	text_end

        # 

        # LABEL: CeruleanCityBikeShopSign
        # 	text_far _CeruleanCityBikeShopSign

        # 	text_end

        # 

        # LABEL: CeruleanCityGymSign
        # 	text_far _CeruleanCityGymSign

        # 	text_end


