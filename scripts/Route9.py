class Z80_scripts_Route9:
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
        # LABEL: Route9_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route9TrainerHeaders
        self.DE = Route9_ScriptPointers
        self.A = [wRoute9CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute9CurScript], a

        return
        # 

        # LABEL: Route9_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROUTE9_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE9_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE9_END_BATTLE

        # 

        # LABEL: Route9_TextPointers
        # 	def_text_pointers

        # 	dw_const Route9CooltrainerF1Text, TEXT_ROUTE9_COOLTRAINER_F1

        # 	dw_const Route9CooltrainerM1Text, TEXT_ROUTE9_COOLTRAINER_M1

        # 	dw_const Route9CooltrainerM2Text, TEXT_ROUTE9_COOLTRAINER_M2

        # 	dw_const Route9CooltrainerF2Text, TEXT_ROUTE9_COOLTRAINER_F2

        # 	dw_const Route9Hiker1Text,        TEXT_ROUTE9_HIKER1

        # 	dw_const Route9Hiker2Text,        TEXT_ROUTE9_HIKER2

        # 	dw_const Route9Youngster1Text,    TEXT_ROUTE9_YOUNGSTER1

        # 	dw_const Route9Hiker3Text,        TEXT_ROUTE9_HIKER3

        # 	dw_const Route9Youngster2Text,    TEXT_ROUTE9_YOUNGSTER2

        # 	dw_const PickUpItemText,          TEXT_ROUTE9_TM_TELEPORT

        # 	dw_const Route9SignText,          TEXT_ROUTE9_SIGN

        # 

        # LABEL: Route9TrainerHeaders
        # 	def_trainers

        # LABEL: Route9TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_9_TRAINER_0, 3, Route9CooltrainerF1BattleText, Route9CooltrainerF1EndBattleText, Route9CooltrainerF1AfterBattleText

        # LABEL: Route9TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_9_TRAINER_1, 2, Route9CooltrainerM1BattleText, Route9CooltrainerM1EndBattleText, Route9CooltrainerM1AfterBattleText

        # LABEL: Route9TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_9_TRAINER_2, 4, Route9CooltrainerM2BattleText, Route9CooltrainerM2EndBattleText, Route9CooltrainerM2AfterBattleText

        # LABEL: Route9TrainerHeader3
        # 	trainer EVENT_BEAT_ROUTE_9_TRAINER_3, 2, Route9CooltrainerF2BattleText, Route9CooltrainerF2EndBattleText, Route9CooltrainerF2AfterBattleText

        # LABEL: Route9TrainerHeader4
        # 	trainer EVENT_BEAT_ROUTE_9_TRAINER_4, 2, Route9Hiker1BattleText, Route9Hiker1EndBattleText, Route9Hiker1AfterBattleText

        # LABEL: Route9TrainerHeader5
        # 	trainer EVENT_BEAT_ROUTE_9_TRAINER_5, 3, Route9Hiker2BattleText, Route9Hiker2EndBattleText, Route9Hiker2AfterBattleText

        # LABEL: Route9TrainerHeader6
        # 	trainer EVENT_BEAT_ROUTE_9_TRAINER_6, 4, Route9Youngster1BattleText, Route9Youngster1EndBattleText, Route9Youngster1AfterBattleText

        # LABEL: Route9TrainerHeader7
        # 	trainer EVENT_BEAT_ROUTE_9_TRAINER_7, 2, Route9Hiker3BattleText, Route9Hiker3EndBattleText, Route9Hiker3AfterBattleText

        # LABEL: Route9TrainerHeader8
        # 	trainer EVENT_BEAT_ROUTE_9_TRAINER_8, 2, Route9Youngster2BattleText, Route9Youngster2EndBattleText, Route9Youngster2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route9CooltrainerF1Text
        # 	text_asm

        self.HL = Route9TrainerHeader0
        # Jump to Route9TalkToTrainer
        # 

        # LABEL: Route9CooltrainerM1Text
        # 	text_asm

        self.HL = Route9TrainerHeader1
        # Jump to Route9TalkToTrainer
        # 

        # LABEL: Route9CooltrainerM2Text
        # 	text_asm

        self.HL = Route9TrainerHeader2
        # Jump to Route9TalkToTrainer
        # 

        # LABEL: Route9CooltrainerF2Text
        # 	text_asm

        self.HL = Route9TrainerHeader3
        # Jump to Route9TalkToTrainer
        # 

        # LABEL: Route9Hiker1Text
        # 	text_asm

        self.HL = Route9TrainerHeader4
        # Jump to Route9TalkToTrainer
        # 

        # LABEL: Route9Hiker2Text
        # 	text_asm

        self.HL = Route9TrainerHeader5
        # Jump to Route9TalkToTrainer
        # 

        # LABEL: Route9Youngster1Text
        # 	text_asm

        self.HL = Route9TrainerHeader6
        # Jump to Route9TalkToTrainer
        # 

        # LABEL: Route9Hiker3Text
        # 	text_asm

        self.HL = Route9TrainerHeader7
        # Jump to Route9TalkToTrainer
        # 

        # LABEL: Route9Youngster2Text
        # 	text_asm

        self.HL = Route9TrainerHeader8
        # LABEL: Route9TalkToTrainer
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route9CooltrainerF1BattleText
        # 	text_far _Route9CooltrainerF1BattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerF1EndBattleText
        # 	text_far _Route9CooltrainerF1EndBattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerF1AfterBattleText
        # 	text_far _Route9CooltrainerF1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerM1BattleText
        # 	text_far _Route9CooltrainerM1BattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerM1EndBattleText
        # 	text_far _Route9CooltrainerM1EndBattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerM1AfterBattleText
        # 	text_far _Route9CooltrainerM1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerM2BattleText
        # 	text_far _Route9CooltrainerM2BattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerM2EndBattleText
        # 	text_far _Route9CooltrainerM2EndBattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerM2AfterBattleText
        # 	text_far _Route9CooltrainerM2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerF2BattleText
        # 	text_far _Route9CooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerF2EndBattleText
        # 	text_far _Route9CooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: Route9CooltrainerF2AfterBattleText
        # 	text_far _Route9CooltrainerF2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route9Hiker1BattleText
        # 	text_far _Route9Hiker1BattleText

        # 	text_end

        # 

        # LABEL: Route9Hiker1EndBattleText
        # 	text_far _Route9Hiker1EndBattleText

        # 	text_end

        # 

        # LABEL: Route9Hiker1AfterBattleText
        # 	text_far _Route9Hiker1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route9Hiker2BattleText
        # 	text_far _Route9Hiker2BattleText

        # 	text_end

        # 

        # LABEL: Route9Hiker2EndBattleText
        # 	text_far _Route9Hiker2EndBattleText

        # 	text_end

        # 

        # LABEL: Route9Hiker2AfterBattleText
        # 	text_far _Route9Hiker2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route9Youngster1BattleText
        # 	text_far _Route9Youngster1BattleText

        # 	text_end

        # 

        # LABEL: Route9Youngster1EndBattleText
        # 	text_far _Route9Youngster1EndBattleText

        # 	text_end

        # 

        # LABEL: Route9Youngster1AfterBattleText
        # 	text_far _Route9Youngster1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route9Hiker3BattleText
        # 	text_far _Route9Hiker3BattleText

        # 	text_end

        # 

        # LABEL: Route9Hiker3EndBattleText
        # 	text_far _Route9Hiker3EndBattleText

        # 	text_end

        # 

        # LABEL: Route9Hiker3AfterBattleText
        # 	text_far _Route9Hiker3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route9Youngster2BattleText
        # 	text_far _Route9Youngster2BattleText

        # 	text_end

        # 

        # LABEL: Route9Youngster2EndBattleText
        # 	text_far _Route9Youngster2EndBattleText

        # 	text_end

        # 

        # LABEL: Route9Youngster2AfterBattleText
        # 	text_far _Route9Youngster2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route9SignText
        # 	text_far _Route9SignText

        # 	text_end


