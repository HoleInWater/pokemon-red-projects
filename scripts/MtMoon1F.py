class Z80_scripts_MtMoon1F:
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
        # LABEL: MtMoon1F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = MtMoon1TrainerHeaders
        self.DE = MtMoon1F_ScriptPointers
        self.A = [wMtMoon1FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wMtMoon1FCurScript], a

        return
        # 

        # LABEL: MtMoon1F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_MTMOON1F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_MTMOON1F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_MTMOON1F_END_BATTLE

        # 

        # LABEL: MtMoon1F_TextPointers
        # 	def_text_pointers

        # 	dw_const MtMoon1FHikerText,         TEXT_MTMOON1F_HIKER

        # 	dw_const MtMoon1FYoungster1Text,    TEXT_MTMOON1F_YOUNGSTER1

        # 	dw_const MtMoon1FCooltrainerF1Text, TEXT_MTMOON1F_COOLTRAINER_F1

        # 	dw_const MtMoon1FSuperNerdText,     TEXT_MTMOON1F_SUPER_NERD

        # 	dw_const MtMoon1FCooltrainerF2Text, TEXT_MTMOON1F_COOLTRAINER_F2

        # 	dw_const MtMoon1FYoungster2Text,    TEXT_MTMOON1F_YOUNGSTER2

        # 	dw_const MtMoon1FYoungster3Text,    TEXT_MTMOON1F_YOUNGSTER3

        # 	dw_const PickUpItemText,            TEXT_MTMOON1F_POTION1

        # 	dw_const PickUpItemText,            TEXT_MTMOON1F_MOON_STONE

        # 	dw_const PickUpItemText,            TEXT_MTMOON1F_RARE_CANDY

        # 	dw_const PickUpItemText,            TEXT_MTMOON1F_ESCAPE_ROPE

        # 	dw_const PickUpItemText,            TEXT_MTMOON1F_POTION2

        # 	dw_const PickUpItemText,            TEXT_MTMOON1F_TM_WATER_GUN

        # 	dw_const MtMoon1FBewareZubatSign,   TEXT_MTMOON1F_BEWARE_ZUBAT_SIGN

        # 

        # LABEL: MtMoon1TrainerHeaders
        # 	def_trainers

        # LABEL: MtMoon1TrainerHeader0
        # 	trainer EVENT_BEAT_MT_MOON_1_TRAINER_0, 2, MtMoon1FHikerBattleText, MtMoon1FHikerEndBattleText, MtMoon1FHikerAfterBattleText

        # LABEL: MtMoon1TrainerHeader1
        # 	trainer EVENT_BEAT_MT_MOON_1_TRAINER_1, 3, MtMoon1FYoungster1BattleText, MtMoon1FYoungster1EndBattleText, MtMoon1FYoungster1AfterBattleText

        # LABEL: MtMoon1TrainerHeader2
        # 	trainer EVENT_BEAT_MT_MOON_1_TRAINER_2, 3, MtMoon1FCooltrainerF1BattleText, MtMoon1FCooltrainerF1EndBattleText, MtMoon1FCooltrainerF1AfterBattleText

        # LABEL: MtMoon1TrainerHeader3
        # 	trainer EVENT_BEAT_MT_MOON_1_TRAINER_3, 3, MtMoon1FSuperNerdBattleText, MtMoon1FSuperNerdEndBattleText, MtMoon1FSuperNerdAfterBattleText

        # LABEL: MtMoon1TrainerHeader4
        # 	trainer EVENT_BEAT_MT_MOON_1_TRAINER_4, 3, MtMoon1FCooltrainerF2BattleText, MtMoon1FCooltrainerF2EndBattleText, MtMoon1FCooltrainerF2AfterBattleText

        # LABEL: MtMoon1TrainerHeader5
        # 	trainer EVENT_BEAT_MT_MOON_1_TRAINER_5, 3, MtMoon1FYoungster2BattleText, MtMoon1FYoungster2EndBattleText, MtMoon1FYoungster2AfterBattleText

        # LABEL: MtMoon1TrainerHeader6
        # 	trainer EVENT_BEAT_MT_MOON_1_TRAINER_6, 3, MtMoon1FYoungster3BattleText, MtMoon1FYoungster3EndBattleText, MtMoon1FYoungster3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: MtMoon1FHikerText
        # 	text_asm

        self.HL = MtMoon1TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoon1FYoungster1Text
        # 	text_asm

        self.HL = MtMoon1TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoon1FCooltrainerF1Text
        # 	text_asm

        self.HL = MtMoon1TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoon1FSuperNerdText
        # 	text_asm

        self.HL = MtMoon1TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoon1FCooltrainerF2Text
        # 	text_asm

        self.HL = MtMoon1TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoon1FYoungster2Text
        # 	text_asm

        self.HL = MtMoon1TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoon1FYoungster3Text
        # 	text_asm

        self.HL = MtMoon1TrainerHeader6
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MtMoon1FHikerBattleText
        # 	text_far _MtMoon1FHikerBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FHikerEndBattleText
        # 	text_far _MtMoon1FHikerEndBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FHikerAfterBattleText
        # 	text_far _MtMoon1FHikerAfterBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FYoungster1BattleText
        # 	text_far _MtMoon1FYoungster1BattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FYoungster1EndBattleText
        # 	text_far _MtMoon1FYoungster1EndBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FYoungster1AfterBattleText
        # 	text_far _MtMoon1FYoungster1AfterBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FCooltrainerF1BattleText
        # 	text_far _MtMoon1FCooltrainerF1BattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FCooltrainerF1EndBattleText
        # 	text_far _MtMoon1FCooltrainerF1EndBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FCooltrainerF1AfterBattleText
        # 	text_far _MtMoon1FCooltrainerF1AfterBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FSuperNerdBattleText
        # 	text_far _MtMoon1FSuperNerdBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FSuperNerdEndBattleText
        # 	text_far _MtMoon1FSuperNerdEndBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FSuperNerdAfterBattleText
        # 	text_far _MtMoon1FSuperNerdAfterBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FCooltrainerF2BattleText
        # 	text_far _MtMoon1FCooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FCooltrainerF2EndBattleText
        # 	text_far _MtMoon1FCooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FCooltrainerF2AfterBattleText
        # 	text_far _MtMoon1FCooltrainerF2AfterBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FYoungster2BattleText
        # 	text_far _MtMoon1FYoungster2BattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FYoungster2EndBattleText
        # 	text_far _MtMoon1FYoungster2EndBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FYoungster2AfterBattleText
        # 	text_far _MtMoon1FYoungster2AfterBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FYoungster3BattleText
        # 	text_far _MtMoon1FYoungster3BattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FYoungster3EndBattleText
        # 	text_far _MtMoon1FYoungster3EndBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FYoungster3AfterBattleText
        # 	text_far _MtMoon1FYoungster3AfterBattleText

        # 	text_end

        # 

        # LABEL: MtMoon1FBewareZubatSign
        # 	text_far _MtMoon1FBewareZubatSign

        # 	text_end


