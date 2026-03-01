class Z80_scripts_PokemonTower4F:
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
        # LABEL: PokemonTower4F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = PokemonTower4TrainerHeaders
        self.DE = PokemonTower4F_ScriptPointers
        self.A = [wPokemonTower4FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPokemonTower4FCurScript], a

        return
        # 

        # LABEL: PokemonTower4F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_POKEMONTOWER4F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_POKEMONTOWER4F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_POKEMONTOWER4F_END_BATTLE

        # 

        # LABEL: PokemonTower4F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonTower4FChanneler1Text, TEXT_POKEMONTOWER4F_CHANNELER1

        # 	dw_const PokemonTower4FChanneler2Text, TEXT_POKEMONTOWER4F_CHANNELER2

        # 	dw_const PokemonTower4FChanneler3Text, TEXT_POKEMONTOWER4F_CHANNELER3

        # 	dw_const PickUpItemText,               TEXT_POKEMONTOWER4F_ELIXER

        # 	dw_const PickUpItemText,               TEXT_POKEMONTOWER4F_AWAKENING

        # 	dw_const PickUpItemText,               TEXT_POKEMONTOWER4F_HP_UP

        # 

        # LABEL: PokemonTower4TrainerHeaders
        # 	def_trainers

        # LABEL: PokemonTower4TrainerHeader0
        # 	trainer EVENT_BEAT_POKEMONTOWER_4_TRAINER_0, 2, PokemonTower4FChanneler1BattleText, PokemonTower4FChanneler1EndBattleText, PokemonTower4FChanneler1AfterBattleText

        # LABEL: PokemonTower4TrainerHeader1
        # 	trainer EVENT_BEAT_POKEMONTOWER_4_TRAINER_1, 2, PokemonTower4FChanneler2BattleText, PokemonTower4FChanneler2EndBattleText, PokemonTower4FChanneler2AfterBattleText

        # LABEL: PokemonTower4TrainerHeader2
        # 	trainer EVENT_BEAT_POKEMONTOWER_4_TRAINER_2, 2, PokemonTower4FChanneler3BattleText, PokemonTower4FChanneler3EndBattleText, PokemonTower4FChanneler3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower4FChanneler1Text
        # 	text_asm

        self.HL = PokemonTower4TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower4FChanneler2Text
        # 	text_asm

        self.HL = PokemonTower4TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower4FChanneler3Text
        # 	text_asm

        self.HL = PokemonTower4TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower4FChanneler1BattleText
        # 	text_far _PokemonTower4FChanneler1BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower4FChanneler1EndBattleText
        # 	text_far _PokemonTower4FChanneler1EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower4FChanneler1AfterBattleText
        # 	text_far _PokemonTower4FChanneler1AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower4FChanneler2BattleText
        # 	text_far _PokemonTower4FChanneler2BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower4FChanneler2EndBattleText
        # 	text_far _PokemonTower4FChanneler2EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower4FChanneler2AfterBattleText
        # 	text_far _PokemonTower4FChanneler2AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower4FChanneler3BattleText
        # 	text_far _PokemonTower4FChanneler3BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower4FChanneler3EndBattleText
        # 	text_far _PokemonTower4FChanneler3EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower4FChanneler3AfterBattleText
        # 	text_far _PokemonTower4FChanneler3AfterBattleText

        # 	text_end


