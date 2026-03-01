class Z80_scripts_PokemonTower5F:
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
        # LABEL: PokemonTower5F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = PokemonTower5TrainerHeaders
        self.DE = PokemonTower5F_ScriptPointers
        self.A = [wPokemonTower5FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wPokemonTower5FCurScript], a

        return
        # 

        # LABEL: PokemonTower5F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const PokemonTower5FDefaultScript,           SCRIPT_POKEMONTOWER5F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_POKEMONTOWER5F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_POKEMONTOWER5F_END_BATTLE

        # 

        # LABEL: PokemonTower5FDefaultScript
        self.HL = PokemonTower5FPurifiedZoneCoords
        # self.ArePlayerCoordsInArray()
        # Jump to c, .in_purified_zone
        self.HL = wStatusFlags4
        # 	res BIT_NO_BATTLES, [hl]

        # 	ResetEvent EVENT_IN_PURIFIED_ZONE

        # Jump to CheckFightingMapTrainers
        # .in_purified_zone

        # 	CheckAndSetEvent EVENT_IN_PURIFIED_ZONE

        # 	ret nz

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.HL = wStatusFlags4
        # 	set BIT_NO_BATTLES, [hl]

        # 	predef HealParty

        # self.GBFadeOutToWhite()
        # self.Delay3()
        # self.Delay3()
        # self.GBFadeInFromWhite()
        self.A = TEXT_POKEMONTOWER5F_PURIFIEDZONE
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0
        # 	ld [wJoyIgnore], a

        return
        # 

        # LABEL: PokemonTower5FPurifiedZoneCoords
        # 	dbmapcoord 10,  8

        # 	dbmapcoord 11,  8

        # 	dbmapcoord 10,  9

        # 	dbmapcoord 11,  9

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower5F_TextPointers
        # 	def_text_pointers

        # 	dw_const PokemonTower5FChanneler1Text,   TEXT_POKEMONTOWER5F_CHANNELER1

        # 	dw_const PokemonTower5FChanneler2Text,   TEXT_POKEMONTOWER5F_CHANNELER2

        # 	dw_const PokemonTower5FChanneler3Text,   TEXT_POKEMONTOWER5F_CHANNELER3

        # 	dw_const PokemonTower5FChanneler4Text,   TEXT_POKEMONTOWER5F_CHANNELER4

        # 	dw_const PokemonTower5FChanneler5Text,   TEXT_POKEMONTOWER5F_CHANNELER5

        # 	dw_const PickUpItemText,                 TEXT_POKEMONTOWER5F_NUGGET

        # 	dw_const PokemonTower5FPurifiedZoneText, TEXT_POKEMONTOWER5F_PURIFIEDZONE

        # 

        # LABEL: PokemonTower5TrainerHeaders
        # 	def_trainers 2

        # LABEL: PokemonTower5TrainerHeader0
        # 	trainer EVENT_BEAT_POKEMONTOWER_5_TRAINER_0, 2, PokemonTower5FChanneler2BattleText, PokemonTower5FChanneler2EndBattleText, PokemonTower5FChanneler2AfterBattleText

        # LABEL: PokemonTower5TrainerHeader1
        # 	trainer EVENT_BEAT_POKEMONTOWER_5_TRAINER_1, 3, PokemonTower5FChanneler3BattleText, PokemonTower5FChanneler3EndBattleText, PokemonTower5FChanneler3AfterBattleText

        # LABEL: PokemonTower5TrainerHeader2
        # 	trainer EVENT_BEAT_POKEMONTOWER_5_TRAINER_2, 2, PokemonTower5FChanneler4BattleText, PokemonTower5FChanneler4EndBattleText, PokemonTower5FChanneler4AfterBattleText

        # LABEL: PokemonTower5TrainerHeader3
        # 	trainer EVENT_BEAT_POKEMONTOWER_5_TRAINER_3, 2, PokemonTower5FChanneler5BattleText, PokemonTower5FChanneler5EndBattleText, PokemonTower5FChanneler5AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: PokemonTower5FChanneler1Text
        # 	text_far _PokemonTower5FChanneler1Text

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler2Text
        # 	text_asm

        self.HL = PokemonTower5TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower5FChanneler2BattleText
        # 	text_far _PokemonTower5FChanneler2BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler2EndBattleText
        # 	text_far _PokemonTower5FChanneler2EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler2AfterBattleText
        # 	text_far _PokemonTower5FChanneler2AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler3Text
        # 	text_asm

        self.HL = PokemonTower5TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower5FChanneler3BattleText
        # 	text_far _PokemonTower5FChanneler3BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler3EndBattleText
        # 	text_far _PokemonTower5FChanneler3EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler3AfterBattleText
        # 	text_far _PokemonTower5FChanneler3AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler4Text
        # 	text_asm

        self.HL = PokemonTower5TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower5FChanneler4BattleText
        # 	text_far _PokemonTower5FChanneler4BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler4EndBattleText
        # 	text_far _PokemonTower5FChanneler4EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler4AfterBattleText
        # 	text_far _PokemonTower5FChanneler4AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler5Text
        # 	text_asm

        self.HL = PokemonTower5TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: PokemonTower5FChanneler5BattleText
        # 	text_far _PokemonTower5FChanneler5BattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler5EndBattleText
        # 	text_far _PokemonTower5FChanneler5EndBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FChanneler5AfterBattleText
        # 	text_far _PokemonTower5FChanneler5AfterBattleText

        # 	text_end

        # 

        # LABEL: PokemonTower5FPurifiedZoneText
        # 	text_far _PokemonTower5FPurifiedZoneText

        # 	text_end


