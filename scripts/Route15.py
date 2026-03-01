class Z80_scripts_Route15:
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
        # LABEL: Route15_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route15TrainerHeaders
        self.DE = Route15_ScriptPointers
        self.A = [wRoute15CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute15CurScript], a

        return
        # 

        # LABEL: Route15_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROUTE15_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE15_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE15_END_BATTLE

        # 

        # LABEL: Route15_TextPointers
        # 	def_text_pointers

        # 	dw_const Route15CooltrainerF1Text, TEXT_ROUTE15_COOLTRAINER_F1

        # 	dw_const Route15CooltrainerF2Text, TEXT_ROUTE15_COOLTRAINER_F2

        # 	dw_const Route15CooltrainerM1Text, TEXT_ROUTE15_COOLTRAINER_M1

        # 	dw_const Route15CooltrainerM2Text, TEXT_ROUTE15_COOLTRAINER_M2

        # 	dw_const Route15Beauty1Text,       TEXT_ROUTE15_BEAUTY1

        # 	dw_const Route15Beauty2Text,       TEXT_ROUTE15_BEAUTY2

        # 	dw_const Route15Biker1Text,        TEXT_ROUTE15_BIKER1

        # 	dw_const Route15Biker2Text,        TEXT_ROUTE15_BIKER2

        # 	dw_const Route15CooltrainerF3Text, TEXT_ROUTE15_COOLTRAINER_F3

        # 	dw_const Route15CooltrainerF4Text, TEXT_ROUTE15_COOLTRAINER_F4

        # 	dw_const PickUpItemText,           TEXT_ROUTE15_TM_RAGE

        # 	dw_const Route15SignText,          TEXT_ROUTE15_SIGN

        # 

        # LABEL: Route15TrainerHeaders
        # 	def_trainers

        # LABEL: Route15TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_15_TRAINER_0, 2, Route15CooltrainerF1BattleText, Route15CooltrainerF1EndBattleText, Route15CooltrainerF1AfterBattleText

        # LABEL: Route15TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_15_TRAINER_1, 3, Route15CooltrainerF2BattleText, Route15CooltrainerF2EndBattleText, Route15CooltrainerF2AfterBattleText

        # LABEL: Route15TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_15_TRAINER_2, 3, Route15CooltrainerM1BattleText, Route15CooltrainerM1EndBattleText, Route15CooltrainerM1AfterBattleText

        # LABEL: Route15TrainerHeader3
        # 	trainer EVENT_BEAT_ROUTE_15_TRAINER_3, 3, Route15CooltrainerM2BattleText, Route15CooltrainerM2EndBattleText, Route15CooltrainerM2AfterBattleText

        # LABEL: Route15TrainerHeader4
        # 	trainer EVENT_BEAT_ROUTE_15_TRAINER_4, 2, Route15Beauty1BattleText, Route15Beauty1EndBattleText, Route15Beauty1AfterBattleText

        # LABEL: Route15TrainerHeader5
        # 	trainer EVENT_BEAT_ROUTE_15_TRAINER_5, 3, Route15Beauty2BattleText, Route15Beauty2EndBattleText, Route15Beauty2AfterBattleText

        # LABEL: Route15TrainerHeader6
        # 	trainer EVENT_BEAT_ROUTE_15_TRAINER_6, 3, Route15Biker1BattleText, Route15Biker1EndBattleText, Route15Biker1AfterBattleText

        # LABEL: Route15TrainerHeader7
        # 	trainer EVENT_BEAT_ROUTE_15_TRAINER_7, 3, Route15Biker2BattleText, Route15Biker2EndBattleText, Route15Biker2AfterBattleText

        # LABEL: Route15TrainerHeader8
        # 	trainer EVENT_BEAT_ROUTE_15_TRAINER_8, 3, Route15CooltrainerF3BattleText, Route15CooltrainerF3EndBattleText, Route15CooltrainerF3AfterBattleText

        # LABEL: Route15TrainerHeader9
        # 	trainer EVENT_BEAT_ROUTE_15_TRAINER_9, 3, Route15CooltrainerF4BattleText, Route15CooltrainerF4EndBattleText, Route15CooltrainerF4AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route15CooltrainerF1Text
        # 	text_asm

        self.HL = Route15TrainerHeader0
        # Jump to Route15TalkToTrainer
        # 

        # LABEL: Route15CooltrainerF2Text
        # 	text_asm

        self.HL = Route15TrainerHeader1
        # Jump to Route15TalkToTrainer
        # 

        # LABEL: Route15CooltrainerM1Text
        # 	text_asm

        self.HL = Route15TrainerHeader2
        # Jump to Route15TalkToTrainer
        # 

        # LABEL: Route15CooltrainerM2Text
        # 	text_asm

        self.HL = Route15TrainerHeader3
        # Jump to Route15TalkToTrainer
        # 

        # LABEL: Route15Beauty1Text
        # 	text_asm

        self.HL = Route15TrainerHeader4
        # Jump to Route15TalkToTrainer
        # 

        # LABEL: Route15Beauty2Text
        # 	text_asm

        self.HL = Route15TrainerHeader5
        # Jump to Route15TalkToTrainer
        # 

        # LABEL: Route15Biker1Text
        # 	text_asm

        self.HL = Route15TrainerHeader6
        # Jump to Route15TalkToTrainer
        # 

        # LABEL: Route15Biker2Text
        # 	text_asm

        self.HL = Route15TrainerHeader7
        # Jump to Route15TalkToTrainer
        # 

        # LABEL: Route15CooltrainerF3Text
        # 	text_asm

        self.HL = Route15TrainerHeader8
        # Jump to Route15TalkToTrainer
        # 

        # LABEL: Route15CooltrainerF4Text
        # 	text_asm

        self.HL = Route15TrainerHeader9
        # LABEL: Route15TalkToTrainer
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route15CooltrainerF1BattleText
        # 	text_far _Route15CooltrainerF1BattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF1EndBattleText
        # 	text_far _Route15CooltrainerF1EndBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF1AfterBattleText
        # 	text_far _Route15CooltrainerF1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF2BattleText
        # 	text_far _Route15CooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF2EndBattleText
        # 	text_far _Route15CooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF2AfterBattleText
        # 	text_far _Route15CooltrainerF2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerM1BattleText
        # 	text_far _Route15CooltrainerM1BattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerM1EndBattleText
        # 	text_far _Route15CooltrainerM1EndBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerM1AfterBattleText
        # 	text_far _Route15CooltrainerM1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerM2BattleText
        # 	text_far _Route15CooltrainerM2BattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerM2EndBattleText
        # 	text_far _Route15CooltrainerM2EndBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerM2AfterBattleText
        # 	text_far _Route15CooltrainerM2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route15Beauty1BattleText
        # 	text_far _Route15Beauty1BattleText

        # 	text_end

        # 

        # LABEL: Route15Beauty1EndBattleText
        # 	text_far _Route15Beauty1EndBattleText

        # 	text_end

        # 

        # LABEL: Route15Beauty1AfterBattleText
        # 	text_far _Route15Beauty1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route15Beauty2BattleText
        # 	text_far _Route15Beauty2BattleText

        # 	text_end

        # 

        # LABEL: Route15Beauty2EndBattleText
        # 	text_far _Route15Beauty2EndBattleText

        # 	text_end

        # 

        # LABEL: Route15Beauty2AfterBattleText
        # 	text_far _Route15Beauty2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route15Biker1BattleText
        # 	text_far _Route15Biker1BattleText

        # 	text_end

        # 

        # LABEL: Route15Biker1EndBattleText
        # 	text_far _Route15Biker1EndBattleText

        # 	text_end

        # 

        # LABEL: Route15Biker1AfterBattleText
        # 	text_far _Route15Biker1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route15Biker2BattleText
        # 	text_far _Route15Biker2BattleText

        # 	text_end

        # 

        # LABEL: Route15Biker2EndBattleText
        # 	text_far _Route15Biker2EndBattleText

        # 	text_end

        # 

        # LABEL: Route15Biker2AfterBattleText
        # 	text_far _Route15Biker2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF3BattleText
        # 	text_far _Route15CooltrainerF3BattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF3EndBattleText
        # 	text_far _Route15CooltrainerF3EndBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF3AfterBattleText
        # 	text_far _Route15CooltrainerF3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF4BattleText
        # 	text_far _Route15CooltrainerF4BattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF4EndBattleText
        # 	text_far _Route15CooltrainerF4EndBattleText

        # 	text_end

        # 

        # LABEL: Route15CooltrainerF4AfterBattleText
        # 	text_far _Route15CooltrainerF4AfterBattleText

        # 	text_end

        # 

        # LABEL: Route15SignText
        # 	text_far _Route15SignText

        # 	text_end


