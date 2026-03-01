class Z80_scripts_Route14:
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
        # LABEL: Route14_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route14TrainerHeaders
        self.DE = Route14_ScriptPointers
        self.A = [wRoute14CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute14CurScript], a

        return
        # 

        # LABEL: Route14_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROUTE14_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE14_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE14_END_BATTLE

        # 

        # LABEL: Route14_TextPointers
        # 	def_text_pointers

        # 	dw_const Route14CooltrainerM1Text, TEXT_ROUTE14_COOLTRAINER_M1

        # 	dw_const Route14CooltrainerM2Text, TEXT_ROUTE14_COOLTRAINER_M2

        # 	dw_const Route14CooltrainerM3Text, TEXT_ROUTE14_COOLTRAINER_M3

        # 	dw_const Route14CooltrainerM4Text, TEXT_ROUTE14_COOLTRAINER_M4

        # 	dw_const Route14CooltrainerM5Text, TEXT_ROUTE14_COOLTRAINER_M5

        # 	dw_const Route14CooltrainerM6Text, TEXT_ROUTE14_COOLTRAINER_M6

        # 	dw_const Route14Biker1Text,        TEXT_ROUTE14_BIKER1

        # 	dw_const Route14Biker2Text,        TEXT_ROUTE14_BIKER2

        # 	dw_const Route14Biker3Text,        TEXT_ROUTE14_BIKER3

        # 	dw_const Route14Biker4Text,        TEXT_ROUTE14_BIKER4

        # 	dw_const Route14SignText,          TEXT_ROUTE14_SIGN

        # 

        # LABEL: Route14TrainerHeaders
        # 	def_trainers

        # LABEL: Route14TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_14_TRAINER_0, 2, Route14CooltrainerM1BattleText, Route14CooltrainerM1EndBattleText, Route14CooltrainerM1AfterBattleText

        # LABEL: Route14TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_14_TRAINER_1, 2, Route14CooltrainerM2BattleText, Route14CooltrainerM2EndBattleText, Route14CooltrainerM2AfterBattleText

        # LABEL: Route14TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_14_TRAINER_2, 4, Route14CooltrainerM3BattleText, Route14CooltrainerM3EndBattleText, Route14CooltrainerM3AfterBattleText

        # LABEL: Route14TrainerHeader3
        # 	trainer EVENT_BEAT_ROUTE_14_TRAINER_3, 3, Route14CooltrainerM4BattleText, Route14CooltrainerM4EndBattleText, Route14CooltrainerM4AfterBattleText

        # LABEL: Route14TrainerHeader4
        # 	trainer EVENT_BEAT_ROUTE_14_TRAINER_4, 3, Route14CooltrainerM5BattleText, Route14CooltrainerM5EndBattleText, Route14CooltrainerM5AfterBattleText

        # LABEL: Route14TrainerHeader5
        # 	trainer EVENT_BEAT_ROUTE_14_TRAINER_5, 4, Route14CooltrainerM6BattleText, Route14CooltrainerM6EndBattleText, Route14CooltrainerM6AfterBattleText

        # LABEL: Route14TrainerHeader6
        # 	trainer EVENT_BEAT_ROUTE_14_TRAINER_6, 4, Route14Biker1BattleText, Route14Biker1EndBattleText, Route14Biker1AfterBattleText

        # LABEL: Route14TrainerHeader7
        # 	trainer EVENT_BEAT_ROUTE_14_TRAINER_7, 4, Route14Biker2BattleText, Route14Biker2EndBattleText, Route14Biker2AfterBattleText

        # LABEL: Route14TrainerHeader8
        # 	trainer EVENT_BEAT_ROUTE_14_TRAINER_8, 3, Route14Biker3BattleText, Route14Biker3EndBattleText, Route14Biker3AfterBattleText

        # LABEL: Route14TrainerHeader9
        # 	trainer EVENT_BEAT_ROUTE_14_TRAINER_9, 4, Route14Biker4BattleText, Route14Biker4EndBattleText, Route14Biker4AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route14CooltrainerM1Text
        # 	text_asm

        self.HL = Route14TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route14CooltrainerM1BattleText
        # 	text_far _Route14CooltrainerM1BattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM1EndBattleText
        # 	text_far _Route14CooltrainerM1EndBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM1AfterBattleText
        # 	text_far _Route14CooltrainerM1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM2Text
        # 	text_asm

        self.HL = Route14TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route14CooltrainerM2BattleText
        # 	text_far _Route14CooltrainerM2BattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM2EndBattleText
        # 	text_far _Route14CooltrainerM2EndBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM2AfterBattleText
        # 	text_far _Route14CooltrainerM2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM3Text
        # 	text_asm

        self.HL = Route14TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route14CooltrainerM3BattleText
        # 	text_far _Route14CooltrainerM3BattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM3EndBattleText
        # 	text_far _Route14CooltrainerM3EndBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM3AfterBattleText
        # 	text_far _Route14CooltrainerM3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM4Text
        # 	text_asm

        self.HL = Route14TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route14CooltrainerM4BattleText
        # 	text_far _Route14CooltrainerM4BattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM4EndBattleText
        # 	text_far _Route14CooltrainerM4EndBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM4AfterBattleText
        # 	text_far _Route14CooltrainerM4AfterBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM5Text
        # 	text_asm

        self.HL = Route14TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route14CooltrainerM5BattleText
        # 	text_far _Route14CooltrainerM5BattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM5EndBattleText
        # 	text_far _Route14CooltrainerM5EndBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM5AfterBattleText
        # 	text_far _Route14CooltrainerM5AfterBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM6Text
        # 	text_asm

        self.HL = Route14TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route14CooltrainerM6BattleText
        # 	text_far _Route14CooltrainerM6BattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM6EndBattleText
        # 	text_far _Route14CooltrainerM6EndBattleText

        # 	text_end

        # 

        # LABEL: Route14CooltrainerM6AfterBattleText
        # 	text_far _Route14CooltrainerM6AfterBattleText

        # 	text_end

        # 

        # LABEL: Route14Biker1Text
        # 	text_asm

        self.HL = Route14TrainerHeader6
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route14Biker1BattleText
        # 	text_far _Route14Biker1BattleText

        # 	text_end

        # 

        # LABEL: Route14Biker1EndBattleText
        # 	text_far _Route14Biker1EndBattleText

        # 	text_end

        # 

        # LABEL: Route14Biker1AfterBattleText
        # 	text_far _Route14Biker1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route14Biker2Text
        # 	text_asm

        self.HL = Route14TrainerHeader7
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route14Biker2BattleText
        # 	text_far _Route14Biker2BattleText

        # 	text_end

        # 

        # LABEL: Route14Biker2EndBattleText
        # 	text_far _Route14Biker2EndBattleText

        # 	text_end

        # 

        # LABEL: Route14Biker2AfterBattleText
        # 	text_far _Route14Biker2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route14Biker3Text
        # 	text_asm

        self.HL = Route14TrainerHeader8
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route14Biker3BattleText
        # 	text_far _Route14Biker3BattleText

        # 	text_end

        # 

        # LABEL: Route14Biker3EndBattleText
        # 	text_far _Route14Biker3EndBattleText

        # 	text_end

        # 

        # LABEL: Route14Biker3AfterBattleText
        # 	text_far _Route14Biker3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route14Biker4Text
        # 	text_asm

        self.HL = Route14TrainerHeader9
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route14Biker4BattleText
        # 	text_far _Route14Biker4BattleText

        # 	text_end

        # 

        # LABEL: Route14Biker4EndBattleText
        # 	text_far _Route14Biker4EndBattleText

        # 	text_end

        # 

        # LABEL: Route14Biker4AfterBattleText
        # 	text_far _Route14Biker4AfterBattleText

        # 	text_end

        # 

        # LABEL: Route14SignText
        # 	text_far _Route14SignText

        # 	text_end


