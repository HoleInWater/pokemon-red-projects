class Z80_scripts_PokemonMansion3F:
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
        # LABEL: PokemonMansion3F_Script
        # self.Mansion3CheckReplaceSwitchDoorBlocks()
        # self.EnableAutoTextBoxDrawing()
        self.HL = Mansion3TrainerHeaders
        self.DE = PokemonMansion3F_ScriptPointers
        self.A = [wPokemonMansion3FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPokemonMansion3FCurScript], a

        return
        # 

        # LABEL: Mansion3CheckReplaceSwitchDoorBlocks
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEvent EVENT_MANSION_SWITCH_ON

        # Jump to nz, .switchTurnedOn
        self.A = 0xe
        # 	lb bc, 2, 7

        # self.Mansion2ReplaceBlock()
        self.A = 0x5f
        # 	lb bc, 5, 7

        # self.Mansion2ReplaceBlock()
        return
        # .switchTurnedOn

        self.A = 0x5f
        # 	lb bc, 2, 7

        # self.Mansion2ReplaceBlock()
        self.A = 0xe
        # 	lb bc, 5, 7

        # self.Mansion2ReplaceBlock()
        return
        # 

        # LABEL: PokemonMansion3F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const PokemonMansion3FDefaultScript,         SCRIPT_POKEMONMANSION3F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_POKEMONMANSION3F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_POKEMONMANSION3F_END_BATTLE

        # 

        # LABEL: PokemonMansion3FDefaultScript
        self.HL = .holeCoords
        # self..isPlayerFallingDownHole()
        self.A = [wWhichDungeonWarp]
        self.A = self.A & self.A
        # Jump to z, CheckFightingMapTrainers
        # Compare A with $3
        self.A = POKEMON_MANSION_1F
        # Jump to nz, .fellDownHoleTo1F
        self.A = POKEMON_MANSION_2F
        # .fellDownHoleTo1F

        # 	ld [wDungeonWarpDestinationMap], a

        return
        # 

        # LABEL: .holeCoords
        # 	dbmapcoord 16, 14

        # 	dbmapcoord 17, 14

        # 	dbmapcoord 19, 14

        # 	db -1 ; end

        # 

        # LABEL: .isPlayerFallingDownHole
        self.A = 0
        # 	ld [wWhichDungeonWarp], a

        self.A = [wStatusFlags3]
        # 	bit BIT_ON_DUNGEON_WARP, a

        # 	ret nz

        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = [wCoordIndex]
        # 	ld [wWhichDungeonWarp], a

        self.HL = wStatusFlags3
        # 	set BIT_ON_DUNGEON_WARP, [hl]

        self.HL = wStatusFlags6
        # 	set BIT_DUNGEON_WARP, [hl]

        return
        # 

        # LABEL: Mansion3Script_Switches:
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = 0xTEXT_POKEMONMANSION3F_SWITC
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: PokemonMansion3F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonMansion3FSuperNerdText, TEXT_POKEMONMANSION3F_SUPER_NERD

        # 	dw_const PokemonMansion3FScientistText, TEXT_POKEMONMANSION3F_SCIENTIST

        # 	dw_const PickUpItemText,                TEXT_POKEMONMANSION3F_MAX_POTION

        # 	dw_const PickUpItemText,                TEXT_POKEMONMANSION3F_IRON

        # 	dw_const PokemonMansion3FDiaryText,     TEXT_POKEMONMANSION3F_DIARY

        # 	dw_const PokemonMansion2FSwitchText,    TEXT_POKEMONMANSION3F_SWITCH ; This switch uses the text script from the 2F.

        # 

        # LABEL: Mansion3TrainerHeaders
        # 	def_trainers

        # LABEL: Mansion3TrainerHeader0
        # 	trainer EVENT_BEAT_MANSION_3_TRAINER_0, 0, PokemonMansion3FSuperNerdBattleText, PokemonMansion3FSuperNerdEndBattleText, PokemonMansion3FSuperNerdAfterBattleText

        # LABEL: Mansion3TrainerHeader1
        # 	trainer EVENT_BEAT_MANSION_3_TRAINER_1, 2, PokemonMansion3FScientistBattleText, PokemonMansion3FScientistEndBattleText, PokemonMansion3FScientistAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: PokemonMansion3FSuperNerdText
        # 	text_asm

        self.HL = Mansion3TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonMansion3FScientistText
        # 	text_asm

        self.HL = Mansion3TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonMansion3FSuperNerdBattleText
        # 	text_far _PokemonMansion3FSuperNerdBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion3FSuperNerdEndBattleText
        # 	text_far _PokemonMansion3FSuperNerdEndBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion3FSuperNerdAfterBattleText
        # 	text_far _PokemonMansion3FSuperNerdAfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion3FScientistBattleText
        # 	text_far _PokemonMansion3FScientistBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion3FScientistEndBattleText
        # 	text_far _PokemonMansion3FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion3FScientistAfterBattleText
        # 	text_far _PokemonMansion3FScientistAfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion3FDiaryText
        # 	text_far _PokemonMansion3FDiaryText

        # 	text_end


