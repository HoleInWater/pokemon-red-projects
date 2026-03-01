class Z80_scripts_Route22:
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
        # LABEL: Route22_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route22_ScriptPointers
        self.A = [wRoute22CurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: Route22_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route22DefaultScript,           SCRIPT_ROUTE22_DEFAULT

        # 	dw_const Route22Rival1StartBattleScript, SCRIPT_ROUTE22_RIVAL1_START_BATTLE

        # 	dw_const Route22Rival1AfterBattleScript, SCRIPT_ROUTE22_RIVAL1_AFTER_BATTLE

        # 	dw_const Route22Rival1ExitScript,        SCRIPT_ROUTE22_RIVAL1_EXIT

        # 	dw_const Route22Rival2StartBattleScript, SCRIPT_ROUTE22_RIVAL2_START_BATTLE

        # 	dw_const Route22Rival2AfterBattleScript, SCRIPT_ROUTE22_RIVAL2_AFTER_BATTLE

        # 	dw_const Route22Rival2ExitScript,        SCRIPT_ROUTE22_RIVAL2_EXIT

        # 	dw_const Route22NoopScript,              SCRIPT_ROUTE22_NOOP

        # 

        # LABEL: Route22SetDefaultScript
        self.A = 0  #  SCRIPT_ROUTE22_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wRoute22CurScript], a

        # LABEL: Route22NoopScript
        return
        # 

        # LABEL: Route22GetRivalTrainerNoByStarterScript
        self.A = [wRivalStarter]
        self.B = self.A
        # .next_trainer_no

        self.A = [hli]
        # Compare A with b
        # Jump to z, .got_trainer_no
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .next_trainer_no
        # .got_trainer_no

        self.A = [hl]
        # 	ld [wTrainerNo], a

        return
        # 

        # LABEL: Route22MoveRivalRightScript
        self.DE = Route22RivalMovementData
        self.A = [wSavedCoordIndex]
        # Compare A with $1
        # Jump to z, .skip_first_right
        self.DE = (self.DE + 1) & 0xFF
        # .skip_first_right

        # self.MoveSprite()
        self.A = SPRITE_FACING_RIGHT
        # 	ldh [hSpriteFacingDirection], a

        # Jump to SetSpriteFacingDirectionAndDelay
        # 

        # LABEL: Route22RivalMovementData
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db -1 ; end

        # 

        # LABEL: Route22DefaultScript
        # 	CheckEvent EVENT_ROUTE22_RIVAL_WANTS_BATTLE

        # 	ret z

        self.HL = .Route22RivalBattleCoords
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = [wCoordIndex]
        # 	ld [wSavedCoordIndex], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = PLAYER_DIR_LEFT
        # 	ld [wPlayerMovingDirection], a

        # 	CheckEvent EVENT_1ST_ROUTE22_RIVAL_BATTLE

        # Jump to nz, Route22FirstRivalBattleScript
        # 	CheckEventReuseA EVENT_2ND_ROUTE22_RIVAL_BATTLE

        # Jump to nz, Route22SecondRivalBattleScript
        return
        # 

        # .Route22RivalBattleCoords

        # 	dbmapcoord 29,  4

        # 	dbmapcoord 29,  5

        # 	db -1 ; end

        # 

        # LABEL: Route22FirstRivalBattleScript
        self.A = ROUTE22_RIVAL1
        # 	ld [wEmotionBubbleSpriteIndex], a

        self.A = 0  #  EXCLAMATION_BUBBLE
        # 	ld [wWhichEmotionBubble], a

        # 	predef EmotionBubble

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
        self.A = ROUTE22_RIVAL1
        # 	ldh [hSpriteIndex], a

        # self.Route22MoveRivalRightScript()
        self.A = SCRIPT_ROUTE22_RIVAL1_START_BATTLE
        # 	ld [wRoute22CurScript], a

        return
        # 

        # LABEL: Route22Rival1StartBattleScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = [wSavedCoordIndex]
        # Compare A with 1  #  index of second, lower entry in Route22DefaultScript.Route22RivalBattleCoords
        # Jump to nz, .set_rival_facing_right
        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerMovingDirection], a

        self.A = SPRITE_FACING_UP
        # Jump to .set_rival_facing_direction
        # .set_rival_facing_right

        self.A = SPRITE_FACING_RIGHT
        # .set_rival_facing_direction

        # 	ldh [hSpriteFacingDirection], a

        self.A = ROUTE22_RIVAL1
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = TEXT_ROUTE22_RIVAL1
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = Route22Rival1DefeatedText
        self.DE = Route22Rival1VictoryText
        # self.SaveEndBattleTextPointers()
        self.A = OPP_RIVAL1
        # 	ld [wCurOpponent], a

        self.HL = .StarterTable
        # self.Route22GetRivalTrainerNoByStarterScript()
        self.A = SCRIPT_ROUTE22_RIVAL1_AFTER_BATTLE
        # 	ld [wRoute22CurScript], a

        return
        # 

        # LABEL: .StarterTable
        # ; starter the rival picked, rival trainer number

        # 	db STARTER2, 4

        # 	db STARTER3, 5

        # 	db STARTER1, 6

        # 

        # LABEL: Route22Rival1AfterBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, Route22SetDefaultScript
        self.A = [wSpritePlayerStateData1FacingDirection]
        self.A = self.A & self.A  #  cp SPRITE_FACING_DOWN
        # Jump to nz, .not_facing_down
        self.A = SPRITE_FACING_UP
        # Jump to .set_rival_facing
        # .not_facing_down

        self.A = SPRITE_FACING_RIGHT
        # .set_rival_facing

        # 	ldh [hSpriteFacingDirection], a

        self.A = ROUTE22_RIVAL1
        # 	ldh [hSpriteIndex], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	SetEvent EVENT_BEAT_ROUTE22_RIVAL_1ST_BATTLE

        self.A = TEXT_ROUTE22_RIVAL1
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # 	farcall Music_RivalAlternateStart

        self.A = [wSavedCoordIndex]
        # Compare A with 1  #  index of second, lower entry in Route22DefaultScript.Route22RivalBattleCoords
        # Jump to nz, .exit_movement_2
        # self..RivalExit1Script()
        # Jump to .next_script
        # .exit_movement_2

        # self..RivalExit2Script()
        # .next_script

        self.A = SCRIPT_ROUTE22_RIVAL1_EXIT
        # 	ld [wRoute22CurScript], a

        return
        # 

        # LABEL: .RivalExit1Script
        self.DE = Route22Rival1ExitMovementData1
        # Jump to Route22MoveRival1
        # 

        # LABEL: .RivalExit2Script
        self.DE = Route22Rival1ExitMovementData2
        # LABEL: Route22MoveRival1
        self.A = ROUTE22_RIVAL1
        # 	ldh [hSpriteIndex], a

        # Jump to MoveSprite
        # 

        # LABEL: Route22Rival1ExitMovementData1
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: Route22Rival1ExitMovementData2
        # 	db NPC_MOVEMENT_UP

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: Route22Rival1ExitScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = HS_ROUTE_22_RIVAL_1
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # self.PlayDefaultMusic()
        # 	ResetEvents EVENT_1ST_ROUTE22_RIVAL_BATTLE, EVENT_ROUTE22_RIVAL_WANTS_BATTLE

        self.A = SCRIPT_ROUTE22_DEFAULT
        # 	ld [wRoute22CurScript], a

        return
        # 

        # LABEL: Route22SecondRivalBattleScript
        self.A = ROUTE22_RIVAL2
        # 	ld [wEmotionBubbleSpriteIndex], a

        self.A = 0  #  EXCLAMATION_BUBBLE
        # 	ld [wWhichEmotionBubble], a

        # 	predef EmotionBubble

        self.A = [wWalkBikeSurfState]
        self.A = self.A & self.A
        # Jump to z, .walking
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # .walking

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # 	farcall Music_RivalAlternateTempo

        self.A = ROUTE22_RIVAL2
        # 	ldh [hSpriteIndex], a

        # self.Route22MoveRivalRightScript()
        self.A = SCRIPT_ROUTE22_RIVAL2_START_BATTLE
        # 	ld [wRoute22CurScript], a

        return
        # 

        # LABEL: Route22Rival2StartBattleScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = ROUTE22_RIVAL2
        # 	ldh [hSpriteIndex], a

        self.A = [wSavedCoordIndex]
        # Compare A with 1  #  index of second, lower entry in Route22DefaultScript.Route22RivalBattleCoords
        # Jump to nz, .set_player_direction_left
        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerMovingDirection], a

        self.A = SPRITE_FACING_UP
        # Jump to .set_rival_facing_direction
        # .set_player_direction_left

        self.A = PLAYER_DIR_LEFT
        # 	ld [wPlayerMovingDirection], a

        self.A = SPRITE_FACING_RIGHT
        # .set_rival_facing_direction

        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = TEXT_ROUTE22_RIVAL2
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = Route22Rival2DefeatedText
        self.DE = Route22Rival2VictoryText
        # self.SaveEndBattleTextPointers()
        self.A = OPP_RIVAL2
        # 	ld [wCurOpponent], a

        self.HL = .StarterTable
        # self.Route22GetRivalTrainerNoByStarterScript()
        self.A = SCRIPT_ROUTE22_RIVAL2_AFTER_BATTLE
        # 	ld [wRoute22CurScript], a

        return
        # 

        # LABEL: .StarterTable
        # 	db STARTER2, 10

        # 	db STARTER3, 11

        # 	db STARTER1, 12

        # 

        # LABEL: Route22Rival2AfterBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, Route22SetDefaultScript
        self.A = ROUTE22_RIVAL2
        # 	ldh [hSpriteIndex], a

        self.A = [wSavedCoordIndex]
        # Compare A with 1  #  index of second, lower entry in Route22DefaultScript.Route22RivalBattleCoords
        # Jump to nz, .set_player_direction_left
        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerMovingDirection], a

        self.A = SPRITE_FACING_UP
        # Jump to .set_rival_facing_direction
        # .set_player_direction_left

        self.A = PLAYER_DIR_LEFT
        # 	ld [wPlayerMovingDirection], a

        self.A = SPRITE_FACING_RIGHT
        # .set_rival_facing_direction

        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	SetEvent EVENT_BEAT_ROUTE22_RIVAL_2ND_BATTLE

        self.A = TEXT_ROUTE22_RIVAL2
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # 	farcall Music_RivalAlternateStartAndTempo

        self.A = [wSavedCoordIndex]
        # Compare A with 1  #  index of second, lower entry in Route22DefaultScript.Route22RivalBattleCoords
        # Jump to nz, .exit_movement_2
        # self..RivalExit1Script()
        # Jump to .next_script
        # .exit_movement_2

        # self..RivalExit2Script()
        # .next_script

        self.A = SCRIPT_ROUTE22_RIVAL2_EXIT
        # 	ld [wRoute22CurScript], a

        return
        # 

        # LABEL: .RivalExit1Script
        self.DE = Route22Rival2ExitMovementData1
        # Jump to Route22MoveRival2
        # 

        # LABEL: .RivalExit2Script
        self.DE = Route22Rival2ExitMovementData2
        # LABEL: Route22MoveRival2
        self.A = ROUTE22_RIVAL2
        # 	ldh [hSpriteIndex], a

        # Jump to MoveSprite
        # 

        # LABEL: Route22Rival2ExitMovementData1
        # 	db NPC_MOVEMENT_LEFT

        # LABEL: Route22Rival2ExitMovementData2
        # 	db NPC_MOVEMENT_LEFT

        # 	db NPC_MOVEMENT_LEFT

        # 	db NPC_MOVEMENT_LEFT

        # 	db -1 ; end

        # 

        # LABEL: Route22Rival2ExitScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = HS_ROUTE_22_RIVAL_2
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # self.PlayDefaultMusic()
        # 	ResetEvents EVENT_2ND_ROUTE22_RIVAL_BATTLE, EVENT_ROUTE22_RIVAL_WANTS_BATTLE

        self.A = SCRIPT_ROUTE22_NOOP
        # 	ld [wRoute22CurScript], a

        return
        # 

        # LABEL: Route22_TextPointers
        # 	def_text_pointers

        # 	dw_const Route22Rival1Text,            TEXT_ROUTE22_RIVAL1

        # 	dw_const Route22Rival2Text,            TEXT_ROUTE22_RIVAL2

        # 	dw_const Route22PokemonLeagueSignText, TEXT_ROUTE22_POKEMON_LEAGUE_SIGN

        # 

        # LABEL: Route22Rival1Text
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_ROUTE22_RIVAL_1ST_BATTLE

        # Jump to z, .before_battle
        self.HL = Route22RivalAfterBattleText1
        # self.PrintText()
        # Jump to .text_script_end
        # .before_battle

        self.HL = Route22RivalBeforeBattleText1
        # self.PrintText()
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: Route22Rival2Text
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_ROUTE22_RIVAL_2ND_BATTLE

        # Jump to z, .before_battle
        self.HL = Route22RivalAfterBattleText2
        # self.PrintText()
        # Jump to .text_script_end
        # .before_battle

        self.HL = Route22RivalBeforeBattleText2
        # self.PrintText()
        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: Route22RivalBeforeBattleText1
        # 	text_far _Route22RivalBeforeBattleText1

        # 	text_end

        # 

        # LABEL: Route22RivalAfterBattleText1
        # 	text_far _Route22RivalAfterBattleText1

        # 	text_end

        # 

        # LABEL: Route22Rival1DefeatedText
        # 	text_far _Route22Rival1DefeatedText

        # 	text_end

        # 

        # LABEL: Route22Rival1VictoryText
        # 	text_far _Route22Rival1VictoryText

        # 	text_end

        # 

        # LABEL: Route22RivalBeforeBattleText2
        # 	text_far _Route22RivalBeforeBattleText2

        # 	text_end

        # 

        # LABEL: Route22RivalAfterBattleText2
        # 	text_far _Route22RivalAfterBattleText2

        # 	text_end

        # 

        # LABEL: Route22Rival2DefeatedText
        # 	text_far _Route22Rival2DefeatedText

        # 	text_end

        # 

        # LABEL: Route22Rival2VictoryText
        # 	text_far _Route22Rival2VictoryText

        # 	text_end

        # 

        # LABEL: Route22PokemonLeagueSignText
        # 	text_far _Route22PokemonLeagueSignText

        # 	text_end


