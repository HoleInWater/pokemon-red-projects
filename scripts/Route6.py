class Z80_scripts_Route6:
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
        # LABEL: Route6_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route6TrainerHeaders
        self.DE = Route6_ScriptPointers
        self.A = [wRoute6CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute6CurScript], a

        return
        # 

        # LABEL: Route6_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROUTE6_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE6_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE6_END_BATTLE

        # 

        # LABEL: Route6_TextPointers
        # 	def_text_pointers

        # 	dw_const Route6CooltrainerM1Text,       TEXT_ROUTE6_COOLTRAINER_M1

        # 	dw_const Route6CooltrainerF1Text,       TEXT_ROUTE6_COOLTRAINER_F1

        # 	dw_const Route6Youngster1Text,          TEXT_ROUTE6_YOUNGSTER1

        # 	dw_const Route6CooltrainerM2Text,       TEXT_ROUTE6_COOLTRAINER_M2

        # 	dw_const Route6CooltrainerF2Text,       TEXT_ROUTE6_COOLTRAINER_F2

        # 	dw_const Route6Youngster2Text,          TEXT_ROUTE6_YOUNGSTER2

        # 	dw_const Route6UndergroundPathSignText, TEXT_ROUTE6_UNDERGROUND_PATH_SIGN

        # 

        # LABEL: Route6TrainerHeaders
        # 	def_trainers

        # LABEL: Route6TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_6_TRAINER_0, 0, Route6CooltrainerM1BattleText, Route6CooltrainerM1EndBattleText, Route6CooltrainerAfterBattleText

        # LABEL: Route6TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_6_TRAINER_1, 0, Route6CooltrainerF1BattleText, Route6CooltrainerF1EndBattleText, Route6CooltrainerAfterBattleText

        # LABEL: Route6TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_6_TRAINER_2, 4, Route6Youngster1BattleText, Route6Youngster1EndBattleText, Route6Youngster1AfterBattleText

        # LABEL: Route6TrainerHeader3
        # 	trainer EVENT_BEAT_ROUTE_6_TRAINER_3, 3, Route6CooltrainerM2BattleText, Route6CooltrainerM2EndBattleText, Route6CooltrainerM2AfterBattleText

        # LABEL: Route6TrainerHeader4
        # 	trainer EVENT_BEAT_ROUTE_6_TRAINER_4, 3, Route6CooltrainerF2BattleText, Route6CooltrainerF2EndBattleText, Route6CooltrainerF2AfterBattleText

        # LABEL: Route6TrainerHeader5
        # 	trainer EVENT_BEAT_ROUTE_6_TRAINER_5, 3, Route6Youngster2BattleText, Route6Youngster2EndBattleText, Route6Youngster2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route6CooltrainerM1Text
        # 	text_asm

        self.HL = Route6TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route6CooltrainerM1BattleText
        # 	text_far _Route6CooltrainerM1BattleText

        # 	text_end

        # 

        # LABEL: Route6CooltrainerM1EndBattleText
        # 	text_far _Route6CooltrainerM1EndBattleText

        # 	text_end

        # 

        # LABEL: Route6CooltrainerAfterBattleText
        # 	text_far _Route6CooltrainerAfterBattleText

        # 	text_end

        # 

        # LABEL: Route6CooltrainerF1Text
        # 	text_asm

        self.HL = Route6TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route6CooltrainerF1BattleText
        # 	text_far _Route6CooltrainerF1BattleText

        # 	text_end

        # 

        # LABEL: Route6CooltrainerF1EndBattleText
        # 	text_far _Route6CooltrainerF1EndBattleText

        # 	text_end

        # 

        # LABEL: Route6Youngster1Text
        # 	text_asm

        self.HL = Route6TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route6Youngster1BattleText
        # 	text_far _Route6Youngster1BattleText

        # 	text_end

        # 

        # LABEL: Route6Youngster1EndBattleText
        # 	text_far _Route6Youngster1EndBattleText

        # 	text_end

        # 

        # LABEL: Route6Youngster1AfterBattleText
        # 	text_far _Route6Youngster1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route6CooltrainerM2Text
        # 	text_asm

        self.HL = Route6TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route6CooltrainerM2BattleText
        # 	text_far _Route6CooltrainerM2BattleText

        # 	text_end

        # 

        # LABEL: Route6CooltrainerM2EndBattleText
        # 	text_far _Route6CooltrainerM2EndBattleText

        # 	text_end

        # 

        # LABEL: Route6CooltrainerM2AfterBattleText
        # 	text_far _Route6CooltrainerM2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route6CooltrainerF2Text
        # 	text_asm

        self.HL = Route6TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route6CooltrainerF2BattleText
        # 	text_far _Route6CooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: Route6CooltrainerF2EndBattleText
        # 	text_far _Route6CooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: Route6CooltrainerF2AfterBattleText
        # 	text_far _Route6CooltrainerF2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route6Youngster2Text
        # 	text_asm

        self.HL = Route6TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route6Youngster2BattleText
        # 	text_far _Route6Youngster2BattleText

        # 	text_end

        # 

        # LABEL: Route6Youngster2EndBattleText
        # 	text_far _Route6Youngster2EndBattleText

        # 	text_end

        # 

        # LABEL: Route6Youngster2AfterBattleText
        # 	text_far _Route6Youngster2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route6UndergroundPathSignText
        # 	text_far _Route6UndergroundPathSignText

        # 	text_end


