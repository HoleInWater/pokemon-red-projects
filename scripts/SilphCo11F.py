class Z80_scripts_SilphCo11F:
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
        # LABEL: SilphCo11F_Script
        # self.SilphCo11FGateCallbackScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = SilphCo11TrainerHeaders
        self.DE = SilphCo11F_ScriptPointers
        self.A = [wSilphCo11FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSilphCo11FCurScript], a

        return
        # 

        # LABEL: SilphCo11FGateCallbackScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        self.HL = SilphCo11GateCoords
        # self.SilphCo11F_SetCardKeyDoorYScript()
        # self.SilphCo11FSetUnlockedDoorEventScript()
        # 	CheckEvent EVENT_SILPH_CO_11_UNLOCKED_DOOR

        # 	ret nz

        self.A = 0x20
        # 	ld [wNewTileBlockID], a

        # 	lb bc, 6, 3

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: SilphCo11GateCoords
        # 	dbmapcoord  3,  6

        # 	db -1 ; end

        # 

        # LABEL: SilphCo11F_SetCardKeyDoorYScript
        # Stack operation: push hl
        self.HL = wCardKeyDoorY
        self.A = [hli]
        self.B = self.A
        self.A = [hl]
        self.C = self.A
        self.A = 0
        # 	ldh [hUnlockedSilphCoDoors], a

        # Stack operation: pop hl
        # .loop_check_doors

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .exit_loop
        # Stack operation: push hl
        self.HL = hUnlockedSilphCoDoors
        # 	inc [hl]

        # Stack operation: pop hl
        # Compare A with b
        # Jump to z, .check_y_coord
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop_check_doors
        # .check_y_coord

        self.A = [hli]
        # Compare A with c
        # Jump to nz, .loop_check_doors
        self.HL = wCardKeyDoorY
        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], a

        return
        # .exit_loop

        self.A = 0
        # 	ldh [hUnlockedSilphCoDoors], a

        return
        # 

        # LABEL: SilphCo11FSetUnlockedDoorEventScript
        # 	ldh a, [hUnlockedSilphCoDoors]

        self.A = self.A & self.A
        # 	ret z

        # 	SetEvent EVENT_SILPH_CO_11_UNLOCKED_DOOR

        return
        # 

        # LABEL: SilphCo11FTeamRocketLeavesScript
        self.HL = .HideMissableObjectIDs
        # .hide_loop

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .done_hiding
        # Stack operation: push hl
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # Stack operation: pop hl
        # Jump to .hide_loop
        # .done_hiding

        self.HL = .ShowMissableObjectIDs
        # .show_loop

        self.A = [hli]
        # Compare A with -1
        # 	ret z

        # Stack operation: push hl
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        # Stack operation: pop hl
        # Jump to .show_loop
        # 

        # LABEL: .ShowMissableObjectIDs
        # 	db HS_SAFFRON_CITY_8

        # 	db HS_SAFFRON_CITY_9

        # 	db HS_SAFFRON_CITY_A

        # 	db HS_SAFFRON_CITY_B

        # 	db HS_SAFFRON_CITY_C

        # 	db HS_SAFFRON_CITY_D

        # 	db -1 ; end

        # 

        # LABEL: .HideMissableObjectIDs
        # 	db HS_SAFFRON_CITY_1

        # 	db HS_SAFFRON_CITY_2

        # 	db HS_SAFFRON_CITY_3

        # 	db HS_SAFFRON_CITY_4

        # 	db HS_SAFFRON_CITY_5

        # 	db HS_SAFFRON_CITY_6

        # 	db HS_SAFFRON_CITY_7

        # 	db HS_SAFFRON_CITY_E

        # 	db HS_SAFFRON_CITY_F

        # 	db HS_SILPH_CO_2F_2

        # 	db HS_SILPH_CO_2F_3

        # 	db HS_SILPH_CO_2F_4

        # 	db HS_SILPH_CO_2F_5

        # 	db HS_SILPH_CO_3F_1

        # 	db HS_SILPH_CO_3F_2

        # 	db HS_SILPH_CO_4F_1

        # 	db HS_SILPH_CO_4F_2

        # 	db HS_SILPH_CO_4F_3

        # 	db HS_SILPH_CO_5F_1

        # 	db HS_SILPH_CO_5F_2

        # 	db HS_SILPH_CO_5F_3

        # 	db HS_SILPH_CO_5F_4

        # 	db HS_SILPH_CO_6F_1

        # 	db HS_SILPH_CO_6F_2

        # 	db HS_SILPH_CO_6F_3

        # 	db HS_SILPH_CO_7F_1

        # 	db HS_SILPH_CO_7F_2

        # 	db HS_SILPH_CO_7F_3

        # 	db HS_SILPH_CO_7F_4

        # 	db HS_SILPH_CO_8F_1

        # 	db HS_SILPH_CO_8F_2

        # 	db HS_SILPH_CO_8F_3

        # 	db HS_SILPH_CO_9F_1

        # 	db HS_SILPH_CO_9F_2

        # 	db HS_SILPH_CO_9F_3

        # 	db HS_SILPH_CO_10F_1

        # 	db HS_SILPH_CO_10F_2

        # 	db HS_SILPH_CO_11F_1

        # 	db HS_SILPH_CO_11F_2

        # 	db HS_SILPH_CO_11F_3

        # 	db -1 ; end

        # 

        # LABEL: SilphCo11FResetCurScript
        self.A = 0
        # 	ld [wJoyIgnore], a

        # ; fallthrough

        # LABEL: SilphCo11FSetCurScript
        # 	ld [wSilphCo11FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: SilphCo11F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const SilphCo11FDefaultScript,               SCRIPT_SILPHCO11F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SILPHCO11F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SILPHCO11F_END_BATTLE

        # 	dw_const SilphCo11FGiovanniBattleFacingScript,  SCRIPT_SILPHCO11F_GIOVANNI_FACING

        # 	dw_const SilphCo11FGiovanniStartBattleScript,   SCRIPT_SILPHCO11F_GIOVANNI_START_BATTLE

        # 	dw_const SilphCo11FGiovanniAfterBattleScript,   SCRIPT_SILPHCO11F_GIOVANNI_AFTER_BATTLE

        # 

        # LABEL: SilphCo11FDefaultScript
        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        # 	ret nz

        self.HL = .PlayerCoordsArray
        # self.ArePlayerCoordsInArray()
        # Jump to nc, CheckFightingMapTrainers
        self.A = [wCoordIndex]
        # 	ld [wSavedCoordIndex], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = TEXT_SILPHCO11F_GIOVANNI
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SILPHCO11F_GIOVANNI
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.DE = .GiovanniMovement
        # self.MoveSprite()
        self.A = SCRIPT_SILPHCO11F_GIOVANNI_FACING
        # Jump to SilphCo11FSetCurScript
        # 

        # LABEL: .PlayerCoordsArray
        # 	dbmapcoord  6, 13

        # 	dbmapcoord  7, 12

        # 	db -1 ; end

        # 

        # LABEL: .GiovanniMovement
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: SilphCo11FSetPlayerAndSpriteFacingDirectionScript
        # 	ld [wPlayerMovingDirection], a

        self.A = SILPHCO11F_GIOVANNI
        # 	ldh [hSpriteIndex], a

        self.A = self.B
        # 	ldh [hSpriteFacingDirection], a

        # Jump to SetSpriteFacingDirectionAndDelay
        # 

        # LABEL: SilphCo11FGiovanniAfterBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, SilphCo11FResetCurScript
        self.A = [wSavedCoordIndex]
        # Compare A with 1  #  index of second, upper-right entry in SilphCo11FDefaultScript.PlayerCoordsArray
        # Jump to z, .face_player_up
        self.A = PLAYER_DIR_LEFT
        self.B = SPRITE_FACING_RIGHT
        # Jump to .continue
        # .face_player_up

        self.A = PLAYER_DIR_UP
        self.B = SPRITE_FACING_DOWN
        # .continue

        # self.SilphCo11FSetPlayerAndSpriteFacingDirectionScript()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = TEXT_SILPHCO11F_GIOVANNI_YOU_RUINED_OUR_PLANS
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.GBFadeOutToBlack()
        # self.SilphCo11FTeamRocketLeavesScript()
        # self.UpdateSprites()
        # self.Delay3()
        # self.GBFadeInFromBlack()
        # 	SetEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        self.A = 0
        # 	ld [wJoyIgnore], a

        # Jump to SilphCo11FSetCurScript
        # 

        # LABEL: SilphCo11FGiovanniBattleFacingScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = SILPHCO11F_GIOVANNI
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.A = [wSavedCoordIndex]
        # Compare A with 1  #  index of second, upper-right entry in SilphCo11FDefaultScript.PlayerCoordsArray
        # Jump to z, .face_player_up
        self.A = PLAYER_DIR_LEFT
        self.B = SPRITE_FACING_RIGHT
        # Jump to .continue
        # .face_player_up

        self.A = PLAYER_DIR_UP
        self.B = SPRITE_FACING_DOWN
        # .continue

        # self.SilphCo11FSetPlayerAndSpriteFacingDirectionScript()
        # self.Delay3()
        self.A = SCRIPT_SILPHCO11F_GIOVANNI_START_BATTLE
        # Jump to SilphCo11FSetCurScript
        # 

        # LABEL: SilphCo11FGiovanniStartBattleScript
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = SilphCo10FGiovanniILostAgainText
        self.DE = SilphCo10FGiovanniILostAgainText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_SILPHCO11F_GIOVANNI_AFTER_BATTLE
        # Jump to SilphCo11FSetCurScript
        # 

        # LABEL: SilphCo11F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo11FSilphPresidentText,            TEXT_SILPHCO11F_SILPH_PRESIDENT

        # 	dw_const SilphCo11FBeautyText,                    TEXT_SILPHCO11F_BEAUTY

        # 	dw_const SilphCo11FGiovanniText,                  TEXT_SILPHCO11F_GIOVANNI

        # 	dw_const SilphCo11FRocket1Text,                   TEXT_SILPHCO11F_ROCKET1

        # 	dw_const SilphCo11FRocket2Text,                   TEXT_SILPHCO11F_ROCKET2

        # 	dw_const SilphCo11FGiovanniYouRuinedOurPlansText, TEXT_SILPHCO11F_GIOVANNI_YOU_RUINED_OUR_PLANS

        # 

        # LABEL: SilphCo11TrainerHeaders
        # 	def_trainers 4

        # LABEL: SilphCo11TrainerHeader0
        # 	trainer EVENT_BEAT_SILPH_CO_11F_TRAINER_0, 4, SilphCo11FRocket1BattleText, SilphCo11FRocket1EndBattleText, SilphCo11FRocket1AfterBattleText

        # LABEL: SilphCo11TrainerHeader1
        # 	trainer EVENT_BEAT_SILPH_CO_11F_TRAINER_1, 3, SilphCo11FRocket2BattleText, SilphCo11FRocket2EndBattleText, SilphCo11FRocket2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SilphCo11FSilphPresidentText
        # 	text_asm

        # 	CheckEvent EVENT_GOT_MASTER_BALL

        # Jump to nz, .got_item
        self.HL = .Text
        # self.PrintText()
        # 	lb bc, MASTER_BALL, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        self.HL = .ReceivedMasterBallText
        # self.PrintText()
        # 	SetEvent EVENT_GOT_MASTER_BALL

        # Jump to .done
        # .bag_full

        self.HL = .NoRoomText
        # self.PrintText()
        # Jump to .done
        # .got_item

        self.HL = .MasterBallDescriptionText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SilphCo11FSilphPresidentText

        # 	text_end

        # 

        # LABEL: .ReceivedMasterBallText
        # 	text_far _SilphCo11FSilphPresidentReceivedMasterBallText

        # 	sound_get_key_item

        # 	text_end

        # 

        # LABEL: .MasterBallDescriptionText
        # 	text_far _SilphCo11FSilphPresidentMasterBallDescriptionText

        # 	text_end

        # 

        # LABEL: .NoRoomText
        # 	text_far _SilphCo11FSilphPresidentNoRoomText

        # 	text_end

        # 

        # LABEL: SilphCo11FBeautyText
        # 	text_far _SilphCo11FBeautyText

        # 	text_end

        # 

        # LABEL: SilphCo11FGiovanniText
        # 	text_far _SilphCo11FGiovanniText

        # 	text_end

        # 

        # LABEL: SilphCo10FGiovanniILostAgainText
        # 	text_far _SilphCo10FGiovanniILostAgainText

        # 	text_end

        # 

        # LABEL: SilphCo11FGiovanniYouRuinedOurPlansText
        # 	text_far _SilphCo11FGiovanniYouRuinedOurPlansText

        # 	text_end

        # 

        # LABEL: SilphCo11FRocket1Text
        # 	text_asm

        self.HL = SilphCo11TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo11FRocket1BattleText
        # 	text_far _SilphCo11FRocket1BattleText

        # 	text_end

        # 

        # LABEL: SilphCo11FRocket1EndBattleText
        # 	text_far _SilphCo11FRocket1EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo11FRocket1AfterBattleText
        # 	text_far _SilphCo11FRocket1AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo11FRocket2Text
        # 	text_asm

        self.HL = SilphCo11TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SilphCo11FRocket2BattleText
        # 	text_far _SilphCo11FRocket2BattleText

        # 	text_end

        # 

        # LABEL: SilphCo11FRocket2EndBattleText
        # 	text_far _SilphCo11FRocket2EndBattleText

        # 	text_end

        # 

        # LABEL: SilphCo11FRocket2AfterBattleText
        # 	text_far _SilphCo11FRocket2AfterBattleText

        # 	text_end

        # 

        # LABEL: SilphCo10FPorygonText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = PORYGON
        # self.DisplayPokedex()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SilphCo10FPorygonText

        # 	text_end


