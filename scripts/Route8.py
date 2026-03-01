class Z80_scripts_Route8:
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
        # LABEL: Route8_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route8TrainerHeaders
        self.DE = Route8_ScriptPointers
        self.A = [wRoute8CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute8CurScript], a

        return
        # 

        # LABEL: Route8_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROUTE8_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE8_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE8_END_BATTLE

        # 

        # LABEL: Route8_TextPointers
        # 	def_text_pointers

        # 	dw_const Route8SuperNerd1Text,      TEXT_ROUTE8_SUPER_NERD1

        # 	dw_const Route8Gambler1Text,        TEXT_ROUTE8_GAMBLER1

        # 	dw_const Route8SuperNerd2Text,      TEXT_ROUTE8_SUPER_NERD2

        # 	dw_const Route8CooltrainerF1Text,   TEXT_ROUTE8_COOLTRAINER_F1

        # 	dw_const Route8SuperNerd3Text,      TEXT_ROUTE8_SUPER_NERD3

        # 	dw_const Route8CooltrainerF2Text,   TEXT_ROUTE8_COOLTRAINER_F2

        # 	dw_const Route8CooltrainerF3Text,   TEXT_ROUTE8_COOLTRAINER_F3

        # 	dw_const Route8Gambler2Text,        TEXT_ROUTE8_GAMBLER2

        # 	dw_const Route8CooltrainerF4Text,   TEXT_ROUTE8_COOLTRAINER_F4

        # 	dw_const Route8UndergroundSignText, TEXT_ROUTE8_UNDERGROUND_SIGN

        # 

        # LABEL: Route8TrainerHeaders
        # 	def_trainers

        # LABEL: Route8TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_8_TRAINER_0, 4, Route8SuperNerd1BattleText, Route8SuperNerd1EndBattleText, Route8SuperNerd1AfterBattleText

        # LABEL: Route8TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_8_TRAINER_1, 4, Route8Gambler1BattleText, Route8Gambler1EndBattleText, Route8Gambler1AfterBattleText

        # LABEL: Route8TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_8_TRAINER_2, 4, Route8SuperNerd2BattleText, Route8SuperNerd2EndBattleText, Route8SuperNerd2AfterBattleText

        # LABEL: Route8TrainerHeader3
        # 	trainer EVENT_BEAT_ROUTE_8_TRAINER_3, 2, Route8CooltrainerF1BattleText, Route8CooltrainerF1EndBattleText, Route8CooltrainerF1AfterBattleText

        # LABEL: Route8TrainerHeader4
        # 	trainer EVENT_BEAT_ROUTE_8_TRAINER_4, 3, Route8SuperNerd3BattleText, Route8SuperNerd3EndBattleText, Route8SuperNerd3AfterBattleText

        # LABEL: Route8TrainerHeader5
        # 	trainer EVENT_BEAT_ROUTE_8_TRAINER_5, 3, Route8CooltrainerF2BattleText, Route8CooltrainerF2EndBattleText, Route8CooltrainerF2AfterBattleText

        # LABEL: Route8TrainerHeader6
        # 	trainer EVENT_BEAT_ROUTE_8_TRAINER_6, 2, Route8CooltrainerF3BattleText, Route8CooltrainerF3EndBattleText, Route8CooltrainerF3AfterBattleText

        # LABEL: Route8TrainerHeader7
        # 	trainer EVENT_BEAT_ROUTE_8_TRAINER_7, 2, Route8Gambler2BattleText, Route8Gambler2EndBattleText, Route8Gambler2AfterBattleText

        # LABEL: Route8TrainerHeader8
        # 	trainer EVENT_BEAT_ROUTE_8_TRAINER_8, 4, Route8CooltrainerF4BattleText, Route8CooltrainerF4EndBattleText, Route8CooltrainerF4AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route8SuperNerd1Text
        # 	text_asm

        self.HL = Route8TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route8SuperNerd1BattleText
        # 	text_far _Route8SuperNerd1BattleText

        # 	text_end

        # 

        # LABEL: Route8SuperNerd1EndBattleText
        # 	text_far _Route8SuperNerd1EndBattleText

        # 	text_end

        # 

        # LABEL: Route8SuperNerd1AfterBattleText
        # 	text_far _Route8SuperNerd1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route8Gambler1Text
        # 	text_asm

        self.HL = Route8TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route8Gambler1BattleText
        # 	text_far _Route8Gambler1BattleText

        # 	text_end

        # 

        # LABEL: Route8Gambler1EndBattleText
        # 	text_far _Route8Gambler1EndBattleText

        # 	text_end

        # 

        # LABEL: Route8Gambler1AfterBattleText
        # 	text_far _Route8Gambler1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route8SuperNerd2Text
        # 	text_asm

        self.HL = Route8TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route8SuperNerd2BattleText
        # 	text_far _Route8SuperNerd2BattleText

        # 	text_end

        # 

        # LABEL: Route8SuperNerd2EndBattleText
        # 	text_far _Route8SuperNerd2EndBattleText

        # 	text_end

        # 

        # LABEL: Route8SuperNerd2AfterBattleText
        # 	text_far _Route8SuperNerd2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF1Text
        # 	text_asm

        self.HL = Route8TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route8CooltrainerF1BattleText
        # 	text_far _Route8CooltrainerF1BattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF1EndBattleText
        # 	text_far _Route8CooltrainerF1EndBattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF1AfterBattleText
        # 	text_far _Route8CooltrainerF1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route8SuperNerd3Text
        # 	text_asm

        self.HL = Route8TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route8SuperNerd3BattleText
        # 	text_far _Route8SuperNerd3BattleText

        # 	text_end

        # 

        # LABEL: Route8SuperNerd3EndBattleText
        # 	text_far _Route8SuperNerd3EndBattleText

        # 	text_end

        # 

        # LABEL: Route8SuperNerd3AfterBattleText
        # 	text_far _Route8SuperNerd3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF2Text
        # 	text_asm

        self.HL = Route8TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route8CooltrainerF2BattleText
        # 	text_far _Route8CooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF2EndBattleText
        # 	text_far _Route8CooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF2AfterBattleText
        # 	text_far _Route8CooltrainerF2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF3Text
        # 	text_asm

        self.HL = Route8TrainerHeader6
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route8CooltrainerF3BattleText
        # 	text_far _Route8CooltrainerF3BattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF3EndBattleText
        # 	text_far _Route8CooltrainerF3EndBattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF3AfterBattleText
        # 	text_far _Route8CooltrainerF3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route8Gambler2Text
        # 	text_asm

        self.HL = Route8TrainerHeader7
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route8Gambler2BattleText
        # 	text_far _Route8Gambler2BattleText

        # 	text_end

        # 

        # LABEL: Route8Gambler2EndBattleText
        # 	text_far _Route8Gambler2EndBattleText

        # 	text_end

        # 

        # LABEL: Route8Gambler2AfterBattleText
        # 	text_far _Route8Gambler2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF4Text
        # 	text_asm

        self.HL = Route8TrainerHeader8
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route8CooltrainerF4BattleText
        # 	text_far _Route8CooltrainerF4BattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF4EndBattleText
        # 	text_far _Route8CooltrainerF4EndBattleText

        # 	text_end

        # 

        # LABEL: Route8CooltrainerF4AfterBattleText
        # 	text_far _Route8CooltrainerF4AfterBattleText

        # 	text_end

        # 

        # LABEL: Route8UndergroundSignText
        # 	text_far _Route8UndergroundSignText

        # 	text_end


