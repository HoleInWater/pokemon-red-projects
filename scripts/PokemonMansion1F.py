class Z80_scripts_PokemonMansion1F:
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
        # LABEL: PokemonMansion1F_Script
        # self.Mansion1CheckReplaceSwitchDoorBlocks()
        # self.EnableAutoTextBoxDrawing()
        self.HL = Mansion1TrainerHeaders
        self.DE = PokemonMansion1F_ScriptPointers
        self.A = [wPokemonMansion1FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPokemonMansion1FCurScript], a

        return
        # 

        # LABEL: Mansion1CheckReplaceSwitchDoorBlocks
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_1, [hl]

        # 	res BIT_CUR_MAP_LOADED_1, [hl]

        # 	ret z

        # 	CheckEvent EVENT_MANSION_SWITCH_ON

        # Jump to nz, .switchTurnedOn
        # 	lb bc, 6, 12

        # self.Mansion1LoadEmptyFloorTileBlock()
        # 	lb bc, 3, 8

        # self.Mansion1LoadHorizontalGateBlock()
        # 	lb bc, 8, 10

        # self.Mansion1LoadHorizontalGateBlock()
        # 	lb bc, 13, 13

        # Jump to Mansion1LoadHorizontalGateBlock
        # .switchTurnedOn

        # 	lb bc, 6, 12

        # self.Mansion1LoadHorizontalGateBlock()
        # 	lb bc, 3, 8

        # self.Mansion1LoadEmptyFloorTileBlock()
        # 	lb bc, 8, 10

        # self.Mansion1LoadEmptyFloorTileBlock()
        # 	lb bc, 13, 13

        # Jump to Mansion1LoadEmptyFloorTileBlock
        # 

        # LABEL: Mansion1LoadHorizontalGateBlock
        self.A = 0x2d
        # 	ld [wNewTileBlockID], a

        # Jump to Mansion1ReplaceBlock
        # 

        # LABEL: Mansion1LoadEmptyFloorTileBlock
        self.A = 0xe
        # 	ld [wNewTileBlockID], a

        # LABEL: Mansion1ReplaceBlock
        # 	predef ReplaceTileBlock

        return
        # 

        # LABEL: Mansion1Script_Switches:
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = 0xTEXT_POKEMONMANSION1F_SWITC
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: PokemonMansion1F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_POKEMONMANSION1F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_POKEMONMANSION1F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_POKEMONMANSION1F_END_BATTLE

        # 

        # LABEL: PokemonMansion1F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonMansion1FScientistText, TEXT_POKEMONMANSION1F_SCIENTIST

        # 	dw_const PickUpItemText,                TEXT_POKEMONMANSION1F_ESCAPE_ROPE

        # 	dw_const PickUpItemText,                TEXT_POKEMONMANSION1F_CARBOS

        # 	dw_const PokemonMansion1FSwitchText,    TEXT_POKEMONMANSION1F_SWITCH

        # 

        # LABEL: Mansion1TrainerHeaders
        # 	def_trainers

        # LABEL: Mansion1TrainerHeader0
        # 	trainer EVENT_BEAT_MANSION_1_TRAINER_0, 3, PokemonMansion1FScientistBattleText, PokemonMansion1FScientistEndBattleText, PokemonMansion1FScientistAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: PokemonMansion1FScientistText
        # 	text_asm

        self.HL = Mansion1TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonMansion1FScientistBattleText
        # 	text_far _PokemonMansion1FScientistBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion1FScientistEndBattleText
        # 	text_far _PokemonMansion1FScientistEndBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion1FScientistAfterBattleText
        # 	text_far _PokemonMansion1FScientistAfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonMansion1FSwitchText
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

        self.HL = .NotPressedText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _PokemonMansion1FSwitchText

        # 	text_end

        # 

        # LABEL: .PressedText
        # 	text_far _PokemonMansion1FSwitchPressedText

        # 	text_end

        # 

        # LABEL: .NotPressedText
        # 	text_far _PokemonMansion1FSwitchNotPressedText

        # 	text_end


