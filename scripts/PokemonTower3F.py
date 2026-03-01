class Z80_scripts_PokemonTower3F:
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
        # LABEL: PokemonTower3F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = PokemonTower3TrainerHeaders
        self.DE = PokemonTower3F_ScriptPointers
        self.A = [wPokemonTower3FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPokemonTower3FCurScript], a

        return
        # 

        # LABEL: PokemonTower3F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_POKEMONTOWER3F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_POKEMONTOWER3F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_POKEMONTOWER3F_END_BATTLE

        # 

        # LABEL: PokemonTower3F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonTower3FChanneler1Text, TEXT_POKEMONTOWER3F_CHANNELER1

        # 	dw_const PokemonTower3FChanneler2Text, TEXT_POKEMONTOWER3F_CHANNELER2

        # 	dw_const PokemonTower3FChanneler3Text, TEXT_POKEMONTOWER3F_CHANNELER3

        # 	dw_const PickUpItemText,               TEXT_POKEMONTOWER3F_ESCAPE_ROPE

        # 

        # LABEL: PokemonTower3TrainerHeaders
        # 	def_trainers

        # LABEL: PokemonTower3TrainerHeader0
        # 	trainer EVENT_BEAT_POKEMONTOWER_3_TRAINER_0, 2, PokemonTower3FChanneler1BattleText, PokemonTower3FChanneler1EndBattleText, PokemonTower3FChanneler1AfterBattleText

        # LABEL: PokemonTower3TrainerHeader1
        # 	trainer EVENT_BEAT_POKEMONTOWER_3_TRAINER_1, 3, PokemonTower3FChanneler2BattleText, PokemonTower3FChanneler2EndBattleText, PokemonTower3FChanneler2AfterBattleText

        # LABEL: PokemonTower3TrainerHeader2
        # 	trainer EVENT_BEAT_POKEMONTOWER_3_TRAINER_2, 2, PokemonTower3FChanneler3BattleText, PokemonTower3FChanneler3EndBattleText, PokemonTower3FChanneler3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower3FChanneler1Text
        # 	text_asm

        self.HL = PokemonTower3TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower3FChanneler2Text
        # 	text_asm

        self.HL = PokemonTower3TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower3FChanneler3Text
        # 	text_asm

        self.HL = PokemonTower3TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower3FChanneler1BattleText
        # 	text_far _PokemonTower3FChanneler1BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower3FChanneler1EndBattleText
        # 	text_far _PokemonTower3FChanneler1EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower3FChanneler1AfterBattleText
        # 	text_far _PokemonTower3FChanneler1AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower3FChanneler2BattleText
        # 	text_far _PokemonTower3FChanneler2BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower3FChanneler2EndBattleText
        # 	text_far _PokemonTower3FChanneler2EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower3FChanneler2AfterBattleText
        # 	text_far _PokemonTower3FChanneler2AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower3FChanneler3BattleText
        # 	text_far _PokemonTower3FChanneler3BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower3FChanneler3EndBattleText
        # 	text_far _PokemonTower3FChanneler3EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower3FChanneler3AfterBattleText
        # 	text_far _PokemonTower3FChanneler3AfterBattleText

        # 	text_end


