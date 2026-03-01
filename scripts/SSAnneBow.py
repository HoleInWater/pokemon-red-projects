class Z80_scripts_SSAnneBow:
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
        # LABEL: SSAnneBow_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = SSAnne5TrainerHeaders
        self.DE = SSAnneBow_ScriptPointers
        self.A = [wSSAnneBowCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSSAnneBowCurScript], a

        return
        # 

        # LABEL: SSAnneBow_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SSANNEBOW_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SSANNEBOW_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SSANNEBOW_END_BATTLE

        # 

        # LABEL: SSAnneBow_TextPointers
        # 	def_text_pointers

        # 	dw_const SSAnneBowSuperNerdText,    TEXT_SSANNEBOW_SUPER_NERD

        # 	dw_const SSAnneBowSailor1Text,      TEXT_SSANNEBOW_SAILOR1

        # 	dw_const SSAnneBowCooltrainerMText, TEXT_SSANNEBOW_COOLTRAINER_M

        # 	dw_const SSAnneBowSailor2Text,      TEXT_SSANNEBOW_SAILOR2

        # 	dw_const SSAnneBowSailor3Text,      TEXT_SSANNEBOW_SAILOR3

        # 

        # LABEL: SSAnne5TrainerHeaders
        # 	def_trainers 4

        # LABEL: SSAnne5TrainerHeader0
        # 	trainer EVENT_BEAT_SS_ANNE_5_TRAINER_0, 3, SSAnneBowSailor2BattleText, SSAnneBowSailor2EndBattleText, SSAnneBowSailor2AfterBattleText

        # LABEL: SSAnne5TrainerHeader1
        # 	trainer EVENT_BEAT_SS_ANNE_5_TRAINER_1, 3, SSAnneBowSailor3BattleText, SSAnneBowSailor3EndBattleText, SSAnneBowSailor3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SSAnneBowSuperNerdText
        # 	text_far _SSAnneBowSuperNerdText

        # 	text_end

        # 

        # LABEL: SSAnneBowSailor1Text
        # 	text_far _SSAnneBowSailor1Text

        # 	text_end

        # 

        # LABEL: SSAnneBowCooltrainerMText
        # 	text_far _SSAnneBowCooltrainerMText

        # 	text_end

        # 

        # LABEL: SSAnneBowSailor2Text
        # 	text_asm

        self.HL = SSAnne5TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneBowSailor2BattleText
        # 	text_far _SSAnneBowSailor2BattleText

        # 	text_end

        # 

        # LABEL: SSAnneBowSailor2EndBattleText
        # 	text_far _SSAnneBowSailor2EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnneBowSailor2AfterBattleText
        # 	text_far _SSAnneBowSailor2AfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnneBowSailor3Text
        # 	text_asm

        self.HL = SSAnne5TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneBowSailor3BattleText
        # 	text_far _SSAnneBowSailor3BattleText

        # 	text_end

        # 

        # LABEL: SSAnneBowSailor3EndBattleText
        # 	text_far _SSAnneBowSailor3EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnneBowSailor3AfterBattleText
        # 	text_far _SSAnneBowSailor3AfterBattleText

        # 	text_end


