class Z80_scripts_PokemonMansion2F:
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
        # LABEL: PokemonMansion2F_Script
        # self.Mansion2CheckReplaceSwitchDoorBlocks()
        # self.EnableAutoTextBoxDrawing()
        self.HL = Mansion2TrainerHeaders
        self.DE = PokemonMansion2F_ScriptPointers
        self.A = [wPokemonMansion2FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPokemonMansion2FCurScript], a

        return
        # 

        # LABEL: Mansion2CheckReplaceSwitchDoorBlocks
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEvent EVENT_MANSION_SWITCH_ON

        # Jump to nz, .switchTurnedOn
        self.A = 0xe
        # 	lb bc, 2, 4

        # self.Mansion2ReplaceBlock()
        self.A = 0x54
        # 	lb bc, 4, 9

        # self.Mansion2ReplaceBlock()
        self.A = 0x5f
        # 	lb bc, 11, 3

        # self.Mansion2ReplaceBlock()
        return
        # .switchTurnedOn

        self.A = 0x5f
        # 	lb bc, 2, 4

        # self.Mansion2ReplaceBlock()
        self.A = 0xe
        # 	lb bc, 4, 9

        # self.Mansion2ReplaceBlock()
        self.A = 0xe
        # 	lb bc, 11, 3

        # self.Mansion2ReplaceBlock()
        return
        # 

        # LABEL: Mansion2ReplaceBlock
        # 	ld [wNewTileBlockID], a

        # 	predef_jump ReplaceTileBlock

        # 

        # LABEL: Mansion2Script_Switches:
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = 0xTEXT_POKEMONMANSION2F_SWITC
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: PokemonMansion2F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_POKEMONMANSION2F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_POKEMONMANSION2F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_POKEMONMANSION2F_END_BATTLE

        # 

        # LABEL: PokemonMansion2F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonMansion2FSuperNerdText, TEXT_POKEMONMANSION2F_SUPER_NERD

        # 	dw_const PickUpItemText,                TEXT_POKEMONMANSION2F_CALCIUM

        # 	dw_const PokemonMansion2FDiary1Text,    TEXT_POKEMONMANSION2F_DIARY1

        # 	dw_const PokemonMansion2FDiary2Text,    TEXT_POKEMONMANSION2F_DIARY2

        # 	dw_const PokemonMansion2FSwitchText,    TEXT_POKEMONMANSION2F_SWITCH

        # 

        # LABEL: Mansion2TrainerHeaders
        # 	def_trainers

        # LABEL: Mansion2TrainerHeader0
        # 	trainer EVENT_BEAT_MANSION_2_TRAINER_0, 0, PokemonMansion2FSuperNerdBattleText, PokemonMansion2FSuperNerdEndBattleText, PokemonMansion2FSuperNerdAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: PokemonMansion2FSuperNerdText
        # 	text_asm

        self.HL = Mansion2TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonMansion2FSuperNerdBattleText
        # 	text_far _PokemonMansion2FSuperNerdBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion2FSuperNerdEndBattleText
        # 	text_far _PokemonMansion2FSuperNerdEndBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion2FSuperNerdAfterBattleText
        # 	text_far _PokemonMansion2FSuperNerdAfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion2FDiary1Text
        # 	text_far _PokemonMansion2FDiary1Text

        # 	text_end

        # 

        # LABEL: PokemonMansion2FDiary2Text
        # 	text_far _PokemonMansion2FDiary2Text

        # 	text_end

        # 

        # LABEL: PokemonMansion2FSwitchText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .not_pressed
        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = wCurrentMapScriptFlags
        # 	set BIT_CUR_MAP_LOADED_1, [hl]

        self.HL = .PressedText
        # self.PrintText()
        self.A = SFX_GO_INSIDE
        # self.PlaySound()
        # 	CheckAndSetEvent EVENT_MANSION_SWITCH_ON

        # Jump to z, .done
        # 	ResetEventReuseHL EVENT_MANSION_SWITCH_ON

        # Jump to .done
        # .not_pressed

        self.HL = .NotPressed
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _PokemonMansion2FSwitchText

        # 	text_end

        # 

        # LABEL: .PressedText
        # 	text_far _PokemonMansion2FSwitchPressedText

        # 	text_end

        # 

        # LABEL: .NotPressed
        # 	text_far _PokemonMansion2FSwitchNotPressedText

        # 	text_end


