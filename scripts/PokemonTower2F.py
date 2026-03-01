class Z80_scripts_PokemonTower2F:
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
        # LABEL: PokemonTower2F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = PokemonTower2F_ScriptPointers
        self.A = [wPokemonTower2FCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: PokemonTower2FResetRivalEncounter
        self.A = 0  #  SCRIPT_POKEMONTOWER2F_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wPokemonTower2FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: PokemonTower2F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const PokemonTower2FDefaultScript,       SCRIPT_POKEMONTOWER2F_DEFAULT

        # 	dw_const PokemonTower2FDefeatedRivalScript, SCRIPT_POKEMONTOWER2F_DEFEATED_RIVAL

        # 	dw_const PokemonTower2FRivalExitsScript,    SCRIPT_POKEMONTOWER2F_RIVAL_EXITS

        # 

        # LABEL: PokemonTower2FDefaultScript
        # IF DEF(_DEBUG)

        # self.DebugPressedOrHeldB()
        # 	ret nz

        # ENDC

        # 	CheckEvent EVENT_BEAT_POKEMON_TOWER_RIVAL

        # 	ret nz

        self.HL = PokemonTower2FRivalEncounterEventCoords
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        self.C = BANK(Music_MeetRival)
        self.A = MUSIC_MEET_RIVAL
        # self.PlayMusic()
        # 	ResetEvent EVENT_POKEMON_TOWER_RIVAL_ON_LEFT

        self.A = [wCoordIndex]
        # Compare A with $1
        self.A = PLAYER_DIR_UP
        self.B = SPRITE_FACING_DOWN
        # Jump to nz, .player_below_rival
        # ; the rival is on the left side and the player is on the right side

        # 	SetEvent EVENT_POKEMON_TOWER_RIVAL_ON_LEFT

        self.A = PLAYER_DIR_LEFT
        self.B = SPRITE_FACING_RIGHT
        # .player_below_rival

        # 	ld [wPlayerMovingDirection], a

        self.A = POKEMONTOWER2F_RIVAL
        # 	ldh [hSpriteIndex], a

        self.A = self.B
        # 	ldh [hSpriteFacingDirection], a

        # self.SetSpriteFacingDirectionAndDelay()
        self.A = TEXT_POKEMONTOWER2F_RIVAL
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	ldh [hJoyPressed], a

        return
        # 

        # LABEL: PokemonTower2FRivalEncounterEventCoords
        # 	dbmapcoord 15,  5

        # 	dbmapcoord 14,  6

        # 	db $0F ; end? (should be $ff?)

        # 

        # LABEL: PokemonTower2FDefeatedRivalScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, PokemonTower2FResetRivalEncounter
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	SetEvent EVENT_BEAT_POKEMON_TOWER_RIVAL

        self.A = TEXT_POKEMONTOWER2F_RIVAL
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.DE = PokemonTower2FRivalDownThenRightMovement
        # 	CheckEvent EVENT_POKEMON_TOWER_RIVAL_ON_LEFT

        # Jump to nz, .got_movement
        self.DE = PokemonTower2FRivalRightThenDownMovement
        # .got_movement

        self.A = POKEMONTOWER2F_RIVAL
        # 	ldh [hSpriteIndex], a

        # self.MoveSprite()
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySound()
        # 	farcall Music_RivalAlternateStart

        self.A = SCRIPT_POKEMONTOWER2F_RIVAL_EXITS
        # 	ld [wPokemonTower2FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: PokemonTower2FRivalRightThenDownMovement
        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower2FRivalDownThenRightMovement
        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_RIGHT

        # 	db NPC_MOVEMENT_DOWN

        # 	db NPC_MOVEMENT_DOWN

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower2FRivalExitsScript
        self.A = [wStatusFlags5]
        # 	bit BIT_SCRIPTED_NPC_MOVEMENT, a

        # 	ret nz

        self.A = HS_POKEMON_TOWER_2F_RIVAL
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = 0
        # 	ld [wJoyIgnore], a

        # self.PlayDefaultMusic()
        self.A = SCRIPT_POKEMONTOWER2F_DEFAULT
        # 	ld [wPokemonTower2FCurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: PokemonTower2F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonTower2FRivalText,     TEXT_POKEMONTOWER2F_RIVAL

        # 	dw_const PokemonTower2FChannelerText, TEXT_POKEMONTOWER2F_CHANNELER

        # 

        # LABEL: PokemonTower2FRivalText
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_POKEMON_TOWER_RIVAL

        # Jump to z, .do_battle
        self.HL = .HowsYourDexText
        # self.PrintText()
        # Jump to .text_script_end
        # .do_battle

        self.HL = .WhatBringsYouHereText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = .DefeatedText
        self.DE = .VictoryText
        # self.SaveEndBattleTextPointers()
        self.A = OPP_RIVAL2
        # 	ld [wCurOpponent], a

        # 

        # 	; select which team to use during the encounter

        self.A = [wRivalStarter]
        # Compare A with STARTER2
        # Jump to nz, .NotSquirtle
        self.A = 0x4
        # Jump to .done
        # .NotSquirtle

        # Compare A with STARTER3
        # Jump to nz, .Charmander
        self.A = 0x5
        # Jump to .done
        # .Charmander

        self.A = 0x6
        # .done

        # 	ld [wTrainerNo], a

        # 

        self.A = SCRIPT_POKEMONTOWER2F_DEFEATED_RIVAL
        # 	ld [wPokemonTower2FCurScript], a

        # 	ld [wCurMapScript], a

        # .text_script_end

        # Jump to TextScriptEnd
        # 

        # LABEL: .WhatBringsYouHereText
        # 	text_far _PokemonTower2FRivalWhatBringsYouHereText

        # 	text_end

        # 

        # LABEL: .DefeatedText
        # 	text_far _PokemonTower2FRivalDefeatedText

        # 	text_end

        # 

        # LABEL: .VictoryText
        # 	text_far _PokemonTower2FRivalVictoryText

        # 	text_end

        # 

        # LABEL: .HowsYourDexText
        # 	text_far _PokemonTower2FRivalHowsYourDexText

        # 	text_end

        # 

        # LABEL: PokemonTower2FChannelerText
        # 	text_far _PokemonTower2FChannelerText

        # 	text_end


