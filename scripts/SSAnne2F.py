class Z80_scripts_SSAnne2F:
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
        # LABEL: SSAnne2F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = SSAnne2F_ScriptPointers
        self.A = [wSSAnne2FCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: SSAnne2FResetScripts
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wSSAnne2FCurScript], a

        return
        # 

        # LABEL: SSAnne2F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const SSAnne2FDefaultScript,          SCRIPT_SSANNE2F_DEFAULT

        # 	dw_const SSAnne2FRivalStartBattleScript, SCRIPT_SSANNE2F_RIVAL_START_BATTLE

        # 	dw_const SSAnne2FRivalAfterBattleScript, SCRIPT_SSANNE2F_RIVAL_AFTER_BATTLE

        # 	dw_const SSAnne2FRivalExitScript,        SCRIPT_SSANNE2F_RIVAL_EXIT

        # 	dw_const SSAnne2FNoopScript,             SCRIPT_SSANNE2F_NOOP

        # 

        # LABEL: SSAnne2FNoopScript
        return
        # 

        # LABEL: SSAnne2FDefaultScript
        self.HL = .PlayerCoordinatesArray
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.C = BANK(Music_MeetRival)
        self.A = MUSIC_MEET_RIVAL
        # self.PlayMusic()
        self.A = [wCoordIndex]
        # 	ldh [hSavedCoordIndex], a

        self.A = HS_SS_ANNE_2F_RIVAL
        # 	ld [wMissableObjectIndex], a

        # 	predef ShowObject

        # self.Delay3()
        self.A = SSANNE2F_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	ldh a, [hSavedCoordIndex]

        # Compare A with $2
        # Jump to nz, .player_standing_right
        self.DE = .RivalDownFourMovement
        # Jump to .move_sprite
        # .player_standing_right

        self.DE = .RivalDownThreeMovement
        # .move_sprite

        # self.MoveSprite()
        self.A = SCRIPT_SSANNE2F_RIVAL_START_BATTLE
        # 	ld [wSSAnne2FCurScript], a

        return
        # 

        # LABEL: .RivalDownFourMovement
        # 	db NPC_MOVEMENT_DOWN

        # LABEL: .RivalDownThreeMovement
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: .PlayerCoordinatesArray
        # 	dbmapcoord 36,  8

        # 	dbmapcoord 37,  8

        # 	db -1 ; end

        # 

        # LABEL: SSAnne2FSetFacingDirectionScript
        self.A = [wXCoord]
        # Compare A with 37
        # Jump to nz, .player_standing_left
        self.A = PLAYER_DIR_LEFT
        # 	ld [wPlayerMovingDirection], a

        self.A = SPRITE_FACING_RIGHT
        # Jump to .set_facing_direction
        # .player_standing_left

        self.A = 0  #  SPRITE_FACING_DOWN
        # .set_facing_direction

        # 	ldh [hSpriteFacingDirection], a

        self.A = SSANNE2F_RIVAL
        # 	ldh [hSpriteIndex], a

        # Jump to SetSpriteFacingDirectionAndDelay
        # 

        # LABEL: SSAnne2FRivalStartBattleScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        # self.SSAnne2FSetFacingDirectionScript()
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = TEXT_SSANNE2F_RIVAL
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # self.Delay3()
        self.A = OPP_RIVAL2
        # 	ld [wCurOpponent], a

        # 

        # 	; select which team to use during the encounter

        self.A = [wRivalStarter]
        # Compare A with STARTER2
        # Jump to nz, .NotSquirtle
        self.A = 0x1
        # Jump to .done
        # .NotSquirtle

        # Compare A with STARTER3
        # Jump to nz, .Charmander
        self.A = 0x2
        # Jump to .done
        # .Charmander

        self.A = 0x3
        # .done

        # 	ld [wTrainerNo], a

        # 

        # self.SSAnne2FSetFacingDirectionScript()
        self.A = SCRIPT_SSANNE2F_RIVAL_AFTER_BATTLE
        # 	ld [wSSAnne2FCurScript], a

        return
        # 

        # LABEL: SSAnne2FRivalAfterBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, SSAnne2FResetScripts
        # self.SSAnne2FSetFacingDirectionScript()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = TEXT_SSANNE2F_RIVAL_CUT_MASTER
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SSANNE2F_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteMovementBytesToFF()
        self.A = [wXCoord]
        # Compare A with 37
        # Jump to nz, .player_standing_left
        self.DE = .RivalDownFourMovement
        # Jump to .move_sprite
        # .player_standing_left

        self.DE = .RivalWalkAroundPlayerMovement
        # .move_sprite

        self.A = SSANNE2F_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # 	farcall Music_RivalAlternateStart

        self.A = SCRIPT_SSANNE2F_RIVAL_EXIT
        # 	ld [wSSAnne2FCurScript], a

        return
        # 

        # LABEL: .RivalWalkAroundPlayerMovement
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # LABEL: .RivalDownFourMovement
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: SSAnne2FRivalExitScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = HS_SS_ANNE_2F_RIVAL
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # self.PlayDefaultMusic()
        self.A = SCRIPT_SSANNE2F_NOOP
        # 	ld [wSSAnne2FCurScript], a

        return
        # 

        # LABEL: SSAnne2F_TextPointers
        # 	def_text_pointers

        # 	dw_const SSAnne2FWaiterText,         TEXT_SSANNE2F_WAITER

        # 	dw_const SSAnne2FRivalText,          TEXT_SSANNE2F_RIVAL

        # 	dw_const SSAnne2FRivalCutMasterText, TEXT_SSANNE2F_RIVAL_CUT_MASTER

        # 

        # LABEL: SSAnne2FWaiterText
        # 	text_far _SSAnne2FWaiterText

        # 	text_end

        # 

        # LABEL: SSAnne2FRivalText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = SSAnne2FRivalDefeatedText
        self.DE = SSAnne2FRivalVictoryText
        # self.SaveEndBattleTextPointers()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SSAnne2FRivalText

        # 	text_end

        # 

        # LABEL: SSAnne2FRivalDefeatedText
        # 	text_far _SSAnne2FRivalDefeatedText

        # 	text_end

        # 

        # LABEL: SSAnne2FRivalVictoryText
        # 	text_far _SSAnne2FRivalVictoryText

        # 	text_end

        # 

        # LABEL: SSAnne2FRivalCutMasterText
        # 	text_far _SSAnne2FRivalCutMasterText

        # 	text_end


