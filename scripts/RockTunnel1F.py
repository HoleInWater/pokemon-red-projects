class Z80_scripts_RockTunnel1F:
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
        # LABEL: RockTunnel1F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = RockTunnel1TrainerHeaders
        self.DE = RockTunnel1F_ScriptPointers
        self.A = [wRockTunnel1FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRockTunnel1FCurScript], a

        return
        # 

        # LABEL: RockTunnel1F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROCKTUNNEL1F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROCKTUNNEL1F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROCKTUNNEL1F_END_BATTLE

        # 

        # LABEL: RockTunnel1F_TextPointers
        # 	def_text_pointers

        # 	dw_const RockTunnel1FHiker1Text,        TEXT_ROCKTUNNEL1F_HIKER1

        # 	dw_const RockTunnel1FHiker2Text,        TEXT_ROCKTUNNEL1F_HIKER2

        # 	dw_const RockTunnel1FHiker3Text,        TEXT_ROCKTUNNEL1F_HIKER3

        # 	dw_const RockTunnel1FSuperNerdText,     TEXT_ROCKTUNNEL1F_SUPER_NERD

        # 	dw_const RockTunnel1FCooltrainerF1Text, TEXT_ROCKTUNNEL1F_COOLTRAINER_F1

        # 	dw_const RockTunnel1FCooltrainerF2Text, TEXT_ROCKTUNNEL1F_COOLTRAINER_F2

        # 	dw_const RockTunnel1FCooltrainerF3Text, TEXT_ROCKTUNNEL1F_COOLTRAINER_F3

        # 	dw_const RockTunnel1FSignText,          TEXT_ROCKTUNNEL1F_SIGN

        # 

        # LABEL: RockTunnel1TrainerHeaders
        # 	def_trainers

        # LABEL: RockTunnel1TrainerHeader0
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_1_TRAINER_0, 4, RockTunnel1FHiker1BattleText, RockTunnel1FHiker1EndBattleText, RockTunnel1FHiker1AfterBattleText

        # LABEL: RockTunnel1TrainerHeader1
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_1_TRAINER_1, 4, RockTunnel1FHiker2BattleText, RockTunnel1FHiker2EndBattleText, RockTunnel1FHiker2AfterBattleText

        # LABEL: RockTunnel1TrainerHeader2
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_1_TRAINER_2, 3, RockTunnel1FHiker3BattleText, RockTunnel1FHiker3EndBattleText, RockTunnel1FHiker3AfterBattleText

        # LABEL: RockTunnel1TrainerHeader3
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_1_TRAINER_3, 3, RockTunnel1FSuperNerdBattleText, RockTunnel1FSuperNerdEndBattleText, RockTunnel1FSuperNerdAfterBattleText

        # LABEL: RockTunnel1TrainerHeader4
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_1_TRAINER_4, 4, RockTunnel1FCooltrainerF1BattleText, RockTunnel1FCooltrainerF1EndBattleText, RockTunnel1FCooltrainerF1AfterBattleText

        # LABEL: RockTunnel1TrainerHeader5
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_1_TRAINER_5, 4, RockTunnel1FCooltrainerF2BattleText, RockTunnel1FCooltrainerF2EndBattleText, RockTunnel1FCooltrainerF2AfterBattleText

        # LABEL: RockTunnel1TrainerHeader6
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_1_TRAINER_6, 4, RockTunnel1FCooltrainerF3BattleText, RockTunnel1FCooltrainerF3EndBattleText, RockTunnel1FCooltrainerF3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: RockTunnel1FHiker1Text
        # 	text_asm

        self.HL = RockTunnel1TrainerHeader0
        # Jump to RockTunnel1FTalkToTrainer
        # 

        # LABEL: RockTunnel1FHiker2Text
        # 	text_asm

        self.HL = RockTunnel1TrainerHeader1
        # Jump to RockTunnel1FTalkToTrainer
        # 

        # LABEL: RockTunnel1FHiker3Text
        # 	text_asm

        self.HL = RockTunnel1TrainerHeader2
        # Jump to RockTunnel1FTalkToTrainer
        # 

        # LABEL: RockTunnel1FSuperNerdText
        # 	text_asm

        self.HL = RockTunnel1TrainerHeader3
        # Jump to RockTunnel1FTalkToTrainer
        # 

        # LABEL: RockTunnel1FCooltrainerF1Text
        # 	text_asm

        self.HL = RockTunnel1TrainerHeader4
        # Jump to RockTunnel1FTalkToTrainer
        # 

        # LABEL: RockTunnel1FCooltrainerF2Text
        # 	text_asm

        self.HL = RockTunnel1TrainerHeader5
        # Jump to RockTunnel1FTalkToTrainer
        # 

        # LABEL: RockTunnel1FCooltrainerF3Text
        # 	text_asm

        self.HL = RockTunnel1TrainerHeader6
        # LABEL: RockTunnel1FTalkToTrainer
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RockTunnel1FHiker1BattleText
        # 	text_far _RockTunnel1FHiker1BattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FHiker1EndBattleText
        # 	text_far _RockTunnel1FHiker1EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FHiker1AfterBattleText
        # 	text_far _RockTunnel1FHiker1AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FHiker2BattleText
        # 	text_far _RockTunnel1FHiker2BattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FHiker2EndBattleText
        # 	text_far _RockTunnel1FHiker2EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FHiker2AfterBattleText
        # 	text_far _RockTunnel1FHiker2AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FHiker3BattleText
        # 	text_far _RockTunnel1FHiker3BattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FHiker3EndBattleText
        # 	text_far _RockTunnel1FHiker3EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FHiker3AfterBattleText
        # 	text_far _RockTunnel1FHiker3AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FSuperNerdBattleText
        # 	text_far _RockTunnel1FSuperNerdBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FSuperNerdEndBattleText
        # 	text_far _RockTunnel1FSuperNerdEndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FSuperNerdAfterBattleText
        # 	text_far _RockTunnel1FSuperNerdAfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FCooltrainerF1BattleText
        # 	text_far _RockTunnel1FCooltrainerF1BattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FCooltrainerF1EndBattleText
        # 	text_far _RockTunnel1FCooltrainerF1EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FCooltrainerF1AfterBattleText
        # 	text_far _RockTunnel1FCooltrainerF1AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FCooltrainerF2BattleText
        # 	text_far _RockTunnel1FCooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FCooltrainerF2EndBattleText
        # 	text_far _RockTunnel1FCooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FCooltrainerF2AfterBattleText
        # 	text_far _RockTunnel1FCooltrainerF2AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FCooltrainerF3BattleText
        # 	text_far _RockTunnel1FCooltrainerF3BattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FCooltrainerF3EndBattleText
        # 	text_far _RockTunnel1FCooltrainerF3EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FCooltrainerF3AfterBattleText
        # 	text_far _RockTunnel1FCooltrainerF3AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnel1FSignText
        # 	text_far _RockTunnel1FSignText

        # 	text_end


