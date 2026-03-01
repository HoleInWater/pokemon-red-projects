class Z80_scripts_ViridianForest:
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
        # LABEL: ViridianForest_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = ViridianForestTrainerHeaders
        self.DE = ViridianForest_ScriptPointers
        self.A = [wViridianForestCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wViridianForestCurScript], a

        return
        # 

        # LABEL: ViridianForest_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_VIRIDIANFOREST_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_VIRIDIANFOREST_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_VIRIDIANFOREST_END_BATTLE

        # 

        # LABEL: ViridianForest_TextPointers
        # 	def_text_pointers

        # 	dw_const ViridianForestYoungster1Text,      TEXT_VIRIDIANFOREST_YOUNGSTER1

        # 	dw_const ViridianForestYoungster2Text,      TEXT_VIRIDIANFOREST_YOUNGSTER2

        # 	dw_const ViridianForestYoungster3Text,      TEXT_VIRIDIANFOREST_YOUNGSTER3

        # 	dw_const ViridianForestYoungster4Text,      TEXT_VIRIDIANFOREST_YOUNGSTER4

        # 	dw_const PickUpItemText,                    TEXT_VIRIDIANFOREST_ANTIDOTE

        # 	dw_const PickUpItemText,                    TEXT_VIRIDIANFOREST_POTION

        # 	dw_const PickUpItemText,                    TEXT_VIRIDIANFOREST_POKE_BALL

        # 	dw_const ViridianForestYoungster5Text,      TEXT_VIRIDIANFOREST_YOUNGSTER5

        # 	dw_const ViridianForestTrainerTips1Text,    TEXT_VIRIDIANFOREST_TRAINER_TIPS1

        # 	dw_const ViridianForestUseAntidoteSignText, TEXT_VIRIDIANFOREST_USE_ANTIDOTE_SIGN

        # 	dw_const ViridianForestTrainerTips2Text,    TEXT_VIRIDIANFOREST_TRAINER_TIPS2

        # 	dw_const ViridianForestTrainerTips3Text,    TEXT_VIRIDIANFOREST_TRAINER_TIPS3

        # 	dw_const ViridianForestTrainerTips4Text,    TEXT_VIRIDIANFOREST_TRAINER_TIPS4

        # 	dw_const ViridianForestLeavingSignText,     TEXT_VIRIDIANFOREST_LEAVING_SIGN

        # 

        # LABEL: ViridianForestTrainerHeaders
        # 	def_trainers 2

        # LABEL: ViridianForestTrainerHeader0
        # 	trainer EVENT_BEAT_VIRIDIAN_FOREST_TRAINER_0, 4, ViridianForestYoungster2BattleText, ViridianForestYoungster2EndBattleText, ViridianForestYoungster2AfterBattleText

        # LABEL: ViridianForestTrainerHeader1
        # 	trainer EVENT_BEAT_VIRIDIAN_FOREST_TRAINER_1, 4, ViridianForestYoungster3BattleText, ViridianForestYoungster3EndBattleText, ViridianForestYoungster3AfterBattleText

        # LABEL: ViridianForestTrainerHeader2
        # 	trainer EVENT_BEAT_VIRIDIAN_FOREST_TRAINER_2, 1, ViridianForestYoungster4BattleText, ViridianForestYoungster4EndBattleText, ViridianForestYoungster4AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: ViridianForestYoungster1Text
        # 	text_far _ViridianForestYoungster1Text

        # 	text_end

        # 

        # LABEL: ViridianForestYoungster2Text
        # 	text_asm

        self.HL = ViridianForestTrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianForestYoungster3Text
        # 	text_asm

        self.HL = ViridianForestTrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianForestYoungster4Text
        # 	text_asm

        self.HL = ViridianForestTrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: ViridianForestYoungster2BattleText
        # 	text_far _ViridianForestYoungster2BattleText

        # 	text_end

        # 

        # LABEL: ViridianForestYoungster2EndBattleText
        # 	text_far _ViridianForestYoungster2EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianForestYoungster2AfterBattleText
        # 	text_far _ViridianForestYoungster2AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianForestYoungster3BattleText
        # 	text_far _ViridianForestYoungster3BattleText

        # 	text_end

        # 

        # LABEL: ViridianForestYoungster3EndBattleText
        # 	text_far _ViridianForestYoungster3EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianForestYoungster3AfterBattleText
        # 	text_far _ViridianForestYoungster3AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianForestYoungster4BattleText
        # 	text_far _ViridianForestYoungster4BattleText

        # 	text_end

        # 

        # LABEL: ViridianForestYoungster4EndBattleText
        # 	text_far _ViridianForestYoungster4EndBattleText

        # 	text_end

        # 

        # LABEL: ViridianForestYoungster4AfterBattleText
        # 	text_far _ViridianForestYoungster4AfterBattleText

        # 	text_end

        # 

        # LABEL: ViridianForestYoungster5Text
        # 	text_far _ViridianForestYoungster5Text

        # 	text_end

        # 

        # LABEL: ViridianForestTrainerTips1Text
        # 	text_far _ViridianForestTrainerTips1Text

        # 	text_end

        # 

        # LABEL: ViridianForestUseAntidoteSignText
        # 	text_far _ViridianForestUseAntidoteSignText

        # 	text_end

        # 

        # LABEL: ViridianForestTrainerTips2Text
        # 	text_far _ViridianForestTrainerTips2Text

        # 	text_end

        # 

        # LABEL: ViridianForestTrainerTips3Text
        # 	text_far _ViridianForestTrainerTips3Text

        # 	text_end

        # 

        # LABEL: ViridianForestTrainerTips4Text
        # 	text_far _ViridianForestTrainerTips4Text

        # 	text_end

        # 

        # LABEL: ViridianForestLeavingSignText
        # 	text_far _ViridianForestLeavingSignText

        # 	text_end


