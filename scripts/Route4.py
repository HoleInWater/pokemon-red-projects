class Z80_scripts_Route4:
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
        # LABEL: Route4_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route4TrainerHeaders
        self.DE = Route4_ScriptPointers
        self.A = [wRoute4CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute4CurScript], a

        return
        # 

        # LABEL: Route4_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROUTE4_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE4_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE4_END_BATTLE

        # 

        # LABEL: Route4_TextPointers
        # 	def_text_pointers

        # 	dw_const Route4CooltrainerF1Text, TEXT_ROUTE4_COOLTRAINER_F1

        # 	dw_const Route4CooltrainerF2Text, TEXT_ROUTE4_COOLTRAINER_F2

        # 	dw_const PickUpItemText,          TEXT_ROUTE4_TM_WHIRLWIND

        # 	dw_const PokeCenterSignText,      TEXT_ROUTE4_POKECENTER_SIGN

        # 	dw_const Route4MtMoonSignText,    TEXT_ROUTE4_MT_MOON_SIGN

        # 	dw_const Route4SignText,          TEXT_ROUTE4_SIGN

        # 

        # LABEL: Route4TrainerHeaders
        # 	def_trainers 2

        # LABEL: Route4TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_4_TRAINER_0, 3, Route4CooltrainerF2BattleText, Route4CooltrainerF2EndBattleText, Route4CooltrainerF2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route4CooltrainerF1Text
        # 	text_far _Route4CooltrainerF1Text

        # 	text_end

        # 

        # LABEL: Route4CooltrainerF2Text
        # 	text_asm

        self.HL = Route4TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route4CooltrainerF2BattleText
        # 	text_far _Route4CooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: Route4CooltrainerF2EndBattleText
        # 	text_far _Route4CooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: Route4CooltrainerF2AfterBattleText
        # 	text_far _Route4CooltrainerF2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route4MtMoonSignText
        # 	text_far _Route4MtMoonSignText

        # 	text_end

        # 

        # LABEL: Route4SignText
        # 	text_far _Route4SignText

        # 	text_end


