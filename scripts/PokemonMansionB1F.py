class Z80_scripts_PokemonMansionB1F:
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
        # LABEL: PokemonMansionB1F_Script
        # self.MansionB1FCheckReplaceSwitchDoorBlocks()
        # self.EnableAutoTextBoxDrawing()
        self.HL = Mansion4TrainerHeaders
        self.DE = PokemonMansionB1F_ScriptPointers
        self.A = [wPokemonMansionB1FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPokemonMansionB1FCurScript], a

        return
        # 

        # LABEL: MansionB1FCheckReplaceSwitchDoorBlocks
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEvent EVENT_MANSION_SWITCH_ON

        # Jump to nz, .switchTurnedOn
        self.A = 0xe
        # 	lb bc, 8, 13

        # self.Mansion2ReplaceBlock()
        self.A = 0xe
        # 	lb bc, 11, 6

        # self.Mansion2ReplaceBlock()
        self.A = 0x5f
        # 	lb bc, 3, 4

        # self.Mansion2ReplaceBlock()
        self.A = 0x54
        # 	lb bc, 8, 8

        # self.Mansion2ReplaceBlock()
        return
        # .switchTurnedOn

        self.A = 0x2d
        # 	lb bc, 8, 13

        # self.Mansion2ReplaceBlock()
        self.A = 0x5f
        # 	lb bc, 11, 6

        # self.Mansion2ReplaceBlock()
        self.A = 0xe
        # 	lb bc, 3, 4

        # self.Mansion2ReplaceBlock()
        self.A = 0xe
        # 	lb bc, 8, 8

        # self.Mansion2ReplaceBlock()
        return
        # 

        # LABEL: Mansion4Script_Switches:
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = 0xTEXT_POKEMONMANSIONB1F_SWITC
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: PokemonMansionB1F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_POKEMONMANSIONB1F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_POKEMONMANSIONB1F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_POKEMONMANSIONB1F_END_BATTLE

        # 

        # LABEL: PokemonMansionB1F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonMansionB1FBurglarText,   TEXT_POKEMONMANSIONB1F_BURGLAR

        # 	dw_const PokemonMansionB1FScientistText, TEXT_POKEMONMANSIONB1F_SCIENTIST

        # 	dw_const PickUpItemText,                 TEXT_POKEMONMANSIONB1F_RARE_CANDY

        # 	dw_const PickUpItemText,                 TEXT_POKEMONMANSIONB1F_FULL_RESTORE

        # 	dw_const PickUpItemText,                 TEXT_POKEMONMANSIONB1F_TM_BLIZZARD

        # 	dw_const PickUpItemText,                 TEXT_POKEMONMANSIONB1F_TM_SOLARBEAM

        # 	dw_const PokemonMansionB1FDiaryText,     TEXT_POKEMONMANSIONB1F_DIARY

        # 	dw_const PickUpItemText,                 TEXT_POKEMONMANSIONB1F_SECRET_KEY

        # 	dw_const PokemonMansion2FSwitchText,     TEXT_POKEMONMANSIONB1F_SWITCH ; This switch uses the text script from the 2F.

        # 

        # LABEL: Mansion4TrainerHeaders
        # 	def_trainers

        # LABEL: Mansion4TrainerHeader0
        # 	trainer EVENT_BEAT_MANSION_4_TRAINER_0, 0, PokemonMansionB1FBurglarBattleText, PokemonMansionB1FBurglarEndBattleText, PokemonMansionB1FBurglarAfterBattleText

        # LABEL: Mansion4TrainerHeader1
        # 	trainer EVENT_BEAT_MANSION_4_TRAINER_1, 3, PokemonMansionB1FScientistBattleText, PokemonMansionB1FScientistEndBattleText, PokemonMansionB1FScientistAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: PokemonMansionB1FBurglarText
        # 	text_asm

        self.HL = Mansion4TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonMansionB1FScientistText
        # 	text_asm

        self.HL = Mansion4TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonMansionB1FBurglarBattleText
        # 	text_far _PokemonMansionB1FBurglarBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansionB1FBurglarEndBattleText
        # 	text_far _PokemonMansionB1FBurglarEndBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansionB1FBurglarAfterBattleText
        # 	text_far _PokemonMansionB1FBurglarAfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansionB1FScientistBattleText
        # 	text_far _PokemonMansionB1FScientistBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansionB1FScientistEndBattleText
        # 	text_far _PokemonMansionB1FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansionB1FScientistAfterBattleText
        # 	text_far _PokemonMansionB1FScientistAfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansionB1FDiaryText
        # 	text_far _PokemonMansionB1FDiaryText

        # 	text_end


