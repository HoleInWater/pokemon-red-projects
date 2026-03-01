class Z80_scripts_Route18:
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
        # LABEL: Route18_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route18TrainerHeaders
        self.DE = Route18_ScriptPointers
        self.A = [wRoute18CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute18CurScript], a

        return
        # 

        # LABEL: Route18_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROUTE18_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE18_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE18_END_BATTLE

        # 

        # LABEL: Route18_TextPointers
        # 	def_text_pointers

        # 	dw_const Route18CooltrainerM1Text,   TEXT_ROUTE18_COOLTRAINER_M1

        # 	dw_const Route18CooltrainerM2Text,   TEXT_ROUTE18_COOLTRAINER_M2

        # 	dw_const Route18CooltrainerM3Text,   TEXT_ROUTE18_COOLTRAINER_M3

        # 	dw_const Route18SignText,            TEXT_ROUTE18_SIGN

        # 	dw_const Route18CyclingRoadSignText, TEXT_ROUTE18_CYCLING_ROAD_SIGN

        # 

        # LABEL: Route18TrainerHeaders
        # 	def_trainers

        # LABEL: Route18TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_18_TRAINER_0, 3, Route18CooltrainerM1BattleText, Route18CooltrainerM1EndBattleText, Route18CooltrainerM1AfterBattleText

        # LABEL: Route18TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_18_TRAINER_1, 3, Route18CooltrainerM2BattleText, Route18CooltrainerM2EndBattleText, Route18CooltrainerM2AfterBattleText

        # LABEL: Route18TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_18_TRAINER_2, 4, Route18CooltrainerM3BattleText, Route18CooltrainerM3EndBattleText, Route18CooltrainerM3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route18CooltrainerM1Text
        # 	text_asm

        self.HL = Route18TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route18CooltrainerM1BattleText
        # 	text_far _Route18CooltrainerM1BattleText

        # 	text_end

        # 

        # LABEL: Route18CooltrainerM1EndBattleText
        # 	text_far _Route18CooltrainerM1EndBattleText

        # 	text_end

        # 

        # LABEL: Route18CooltrainerM1AfterBattleText
        # 	text_far _Route18CooltrainerM1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route18CooltrainerM2Text
        # 	text_asm

        self.HL = Route18TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route18CooltrainerM2BattleText
        # 	text_far _Route18CooltrainerM2BattleText

        # 	text_end

        # 

        # LABEL: Route18CooltrainerM2EndBattleText
        # 	text_far _Route18CooltrainerM2EndBattleText

        # 	text_end

        # 

        # LABEL: Route18CooltrainerM2AfterBattleText
        # 	text_far _Route18CooltrainerM2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route18CooltrainerM3Text
        # 	text_asm

        self.HL = Route18TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route18CooltrainerM3BattleText
        # 	text_far _Route18CooltrainerM3BattleText

        # 	text_end

        # 

        # LABEL: Route18CooltrainerM3EndBattleText
        # 	text_far _Route18CooltrainerM3EndBattleText

        # 	text_end

        # 

        # LABEL: Route18CooltrainerM3AfterBattleText
        # 	text_far _Route18CooltrainerM3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route18SignText
        # 	text_far _Route18SignText

        # 	text_end

        # 

        # LABEL: Route18CyclingRoadSignText
        # 	text_far _Route18CyclingRoadSignText

        # 	text_end


