class Z80_scripts_Route19:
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
        # LABEL: Route19_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route19TrainerHeaders
        self.DE = Route19_ScriptPointers
        self.A = [wRoute19CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute19CurScript], a

        return
        # 

        # LABEL: Route19_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROUTE19_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE19_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE19_END_BATTLE

        # 

        # LABEL: Route19_TextPointers
        # 	def_text_pointers

        # 	dw_const Route19CooltrainerM1Text, TEXT_ROUTE19_COOLTRAINER_M1

        # 	dw_const Route19CooltrainerM2Text, TEXT_ROUTE19_COOLTRAINER_M2

        # 	dw_const Route19Swimmer1Text,      TEXT_ROUTE19_SWIMMER1

        # 	dw_const Route19Swimmer2Text,      TEXT_ROUTE19_SWIMMER2

        # 	dw_const Route19Swimmer3Text,      TEXT_ROUTE19_SWIMMER3

        # 	dw_const Route19Swimmer4Text,      TEXT_ROUTE19_SWIMMER4

        # 	dw_const Route19Swimmer5Text,      TEXT_ROUTE19_SWIMMER5

        # 	dw_const Route19Swimmer6Text,      TEXT_ROUTE19_SWIMMER6

        # 	dw_const Route19Swimmer7Text,      TEXT_ROUTE19_SWIMMER7

        # 	dw_const Route19Swimmer8Text,      TEXT_ROUTE19_SWIMMER8

        # 	dw_const Route19SignText,          TEXT_ROUTE19_SIGN

        # 

        # LABEL: Route19TrainerHeaders
        # 	def_trainers

        # LABEL: Route19TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_19_TRAINER_0, 4, Route19CooltrainerM1BattleText, Route19CooltrainerM1EndBattleText, Route19CooltrainerM1AfterBattleText

        # LABEL: Route19TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_19_TRAINER_1, 3, Route19CooltrainerM2BattleText, Route19CooltrainerM2EndBattleText, Route19CooltrainerM2AfterBattleText

        # LABEL: Route19TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_19_TRAINER_2, 3, Route19Swimmer1BattleText, Route19Swimmer1EndBattleText, Route19Swimmer1AfterBattleText

        # LABEL: Route19TrainerHeader3
        # 	trainer EVENT_BEAT_ROUTE_19_TRAINER_3, 4, Route19Swimmer2BattleText, Route19Swimmer2EndBattleText, Route19Swimmer2AfterBattleText

        # LABEL: Route19TrainerHeader4
        # 	trainer EVENT_BEAT_ROUTE_19_TRAINER_4, 4, Route19Swimmer3BattleText, Route19Swimmer3EndBattleText, Route19Swimmer3AfterBattleText

        # LABEL: Route19TrainerHeader5
        # 	trainer EVENT_BEAT_ROUTE_19_TRAINER_5, 4, Route19Swimmer4BattleText, Route19Swimmer4EndBattleText, Route19Swimmer4AfterBattleText

        # LABEL: Route19TrainerHeader6
        # 	trainer EVENT_BEAT_ROUTE_19_TRAINER_6, 3, Route19Swimmer5BattleText, Route19Swimmer5EndBattleText, Route19Swimmer5AfterBattleText

        # LABEL: Route19TrainerHeader7
        # 	trainer EVENT_BEAT_ROUTE_19_TRAINER_7, 4, Route19Swimmer6BattleText, Route19Swimmer6EndBattleText, Route19Swimmer6AfterBattleText

        # LABEL: Route19TrainerHeader8
        # 	trainer EVENT_BEAT_ROUTE_19_TRAINER_8, 4, Route19Swimmer7BattleText, Route19Swimmer7EndBattleText, Route19Swimmer7AfterBattleText

        # LABEL: Route19TrainerHeader9
        # 	trainer EVENT_BEAT_ROUTE_19_TRAINER_9, 4, Route19Swimmer8BattleText, Route19Swimmer8EndBattleText, Route19Swimmer8AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route19CooltrainerM1Text
        # 	text_asm

        self.HL = Route19TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route19CooltrainerM2Text
        # 	text_asm

        self.HL = Route19TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route19Swimmer1Text
        # 	text_asm

        self.HL = Route19TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route19Swimmer2Text
        # 	text_asm

        self.HL = Route19TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route19Swimmer3Text
        # 	text_asm

        self.HL = Route19TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route19Swimmer4Text
        # 	text_asm

        self.HL = Route19TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route19Swimmer5Text
        # 	text_asm

        self.HL = Route19TrainerHeader6
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route19Swimmer6Text
        # 	text_asm

        self.HL = Route19TrainerHeader7
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route19Swimmer7Text
        # 	text_asm

        self.HL = Route19TrainerHeader8
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route19Swimmer8Text
        # 	text_asm

        self.HL = Route19TrainerHeader9
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route19CooltrainerM1BattleText
        # 	text_far _Route19CooltrainerM1BattleText

        # 	text_end

        # 

        # LABEL: Route19CooltrainerM1EndBattleText
        # 	text_far _Route19CooltrainerM1EndBattleText

        # 	text_end

        # 

        # LABEL: Route19CooltrainerM1AfterBattleText
        # 	text_far _Route19CooltrainerM1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route19CooltrainerM2BattleText
        # 	text_far _Route19CooltrainerM2BattleText

        # 	text_end

        # 

        # LABEL: Route19CooltrainerM2EndBattleText
        # 	text_far _Route19CooltrainerM2EndBattleText

        # 	text_end

        # 

        # LABEL: Route19CooltrainerM2AfterBattleText
        # 	text_far _Route19CooltrainerM2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer1BattleText
        # 	text_far _Route19Swimmer1BattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer1EndBattleText
        # 	text_far _Route19Swimmer1EndBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer1AfterBattleText
        # 	text_far _Route19Swimmer1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer2BattleText
        # 	text_far _Route19Swimmer2BattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer2EndBattleText
        # 	text_far _Route19Swimmer2EndBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer2AfterBattleText
        # 	text_far _Route19Swimmer2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer3BattleText
        # 	text_far _Route19Swimmer3BattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer3EndBattleText
        # 	text_far _Route19Swimmer3EndBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer3AfterBattleText
        # 	text_far _Route19Swimmer3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer4BattleText
        # 	text_far _Route19Swimmer4BattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer4EndBattleText
        # 	text_far _Route19Swimmer4EndBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer4AfterBattleText
        # 	text_far _Route19Swimmer4AfterBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer5BattleText
        # 	text_far _Route19Swimmer5BattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer5EndBattleText
        # 	text_far _Route19Swimmer5EndBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer5AfterBattleText
        # 	text_far _Route19Swimmer5AfterBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer6BattleText
        # 	text_far _Route19Swimmer6BattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer6EndBattleText
        # 	text_far _Route19Swimmer6EndBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer6AfterBattleText
        # 	text_far _Route19Swimmer6AfterBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer7BattleText
        # 	text_far _Route19Swimmer7BattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer7EndBattleText
        # 	text_far _Route19Swimmer7EndBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer7AfterBattleText
        # 	text_far _Route19Swimmer7AfterBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer8BattleText
        # 	text_far _Route19Swimmer8BattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer8EndBattleText
        # 	text_far _Route19Swimmer8EndBattleText

        # 	text_end

        # 

        # LABEL: Route19Swimmer8AfterBattleText
        # 	text_far _Route19Swimmer8AfterBattleText

        # 	text_end

        # 

        # LABEL: Route19SignText
        # 	text_far _Route19SignText

        # 	text_end


