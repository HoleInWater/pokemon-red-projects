class Z80_scripts_RockTunnelB1F:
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
        # LABEL: RockTunnelB1F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = RockTunnel2TrainerHeaders
        self.DE = RockTunnelB1F_ScriptPointers
        self.A = [wRockTunnelB1FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRockTunnelB1FCurScript], a

        return
        # 

        # LABEL: RockTunnelB1F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROCKTUNNELB1F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROCKTUNNELB1F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROCKTUNNELB1F_END_BATTLE

        # 

        # LABEL: RockTunnelB1F_TextPointers
        # 	def_text_pointers

        # 	dw_const RockTunnelB1FCooltrainerF1Text, TEXT_ROCKTUNNELB1F_COOLTRAINER_F1

        # 	dw_const RockTunnelB1FHiker1Text,        TEXT_ROCKTUNNELB1F_HIKER1

        # 	dw_const RockTunnelB1FSuperNerd1Text,    TEXT_ROCKTUNNELB1F_SUPER_NERD1

        # 	dw_const RockTunnelB1FSuperNerd2Text,    TEXT_ROCKTUNNELB1F_SUPER_NERD2

        # 	dw_const RockTunnelB1FHiker2Text,        TEXT_ROCKTUNNELB1F_HIKER2

        # 	dw_const RockTunnelB1FCooltrainerF2Text, TEXT_ROCKTUNNELB1F_COOLTRAINER_F2

        # 	dw_const RockTunnelB1FHiker3Text,        TEXT_ROCKTUNNELB1F_HIKER3

        # 	dw_const RockTunnelB1FSuperNerd3Text,    TEXT_ROCKTUNNELB1F_SUPER_NERD3

        # 

        # LABEL: RockTunnel2TrainerHeaders
        # 	def_trainers

        # LABEL: RockTunnel2TrainerHeader0
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_2_TRAINER_0, 4, RockTunnelB1FCooltrainerF1BattleText, RockTunnelB1FCooltrainerF1EndBattleText, RockTunnelB1FCooltrainerF1AfterBattleText

        # LABEL: RockTunnel2TrainerHeader1
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_2_TRAINER_1, 3, RockTunnelB1FHiker1BattleText, RockTunnelB1FHiker1EndBattleText, RockTunnelB1FHiker1AfterBattleText

        # LABEL: RockTunnel2TrainerHeader2
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_2_TRAINER_2, 3, RockTunnelB1FSuperNerd1BattleText, RockTunnelB1FSuperNerd1EndBattleText, RockTunnelB1FSuperNerd1AfterBattleText

        # LABEL: RockTunnel2TrainerHeader3
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_2_TRAINER_3, 4, RockTunnelB1FSuperNerd2BattleText, RockTunnelB1FSuperNerd2EndBattleText, RockTunnelB1FSuperNerd2AfterBattleText

        # LABEL: RockTunnel2TrainerHeader4
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_2_TRAINER_4, 3, RockTunnelB1FHiker2BattleText, RockTunnelB1FHiker2EndBattleText, RockTunnelB1FHiker2AfterBattleText

        # LABEL: RockTunnel2TrainerHeader5
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_2_TRAINER_5, 4, RockTunnelB1FCooltrainerF2BattleText, RockTunnelB1FCooltrainerF2EndBattleText, RockTunnelB1FCooltrainerF2AfterBattleText

        # LABEL: RockTunnel2TrainerHeader6
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_2_TRAINER_6, 3, RockTunnelB1FHiker3BattleText, RockTunnelB1FHiker3EndBattleText, RockTunnelB1FHiker3AfterBattleText

        # LABEL: RockTunnel2TrainerHeader7
        # 	trainer EVENT_BEAT_ROCK_TUNNEL_2_TRAINER_7, 3, RockTunnelB1FSuperNerd3BattleText, RockTunnelB1FSuperNerd3EndBattleText, RockTunnelB1FSuperNerd3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: RockTunnelB1FCooltrainerF1Text
        # 	text_asm

        self.HL = RockTunnel2TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RockTunnelB1FHiker1Text
        # 	text_asm

        self.HL = RockTunnel2TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RockTunnelB1FSuperNerd1Text
        # 	text_asm

        self.HL = RockTunnel2TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RockTunnelB1FSuperNerd2Text
        # 	text_asm

        self.HL = RockTunnel2TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RockTunnelB1FHiker2Text
        # 	text_asm

        self.HL = RockTunnel2TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RockTunnelB1FCooltrainerF2Text
        # 	text_asm

        self.HL = RockTunnel2TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RockTunnelB1FHiker3Text
        # 	text_asm

        self.HL = RockTunnel2TrainerHeader6
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RockTunnelB1FSuperNerd3Text
        # 	text_asm

        self.HL = RockTunnel2TrainerHeader7
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: RockTunnelB1FCooltrainerF1BattleText
        # 	text_far _RockTunnelB1FCooltrainerF1BattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FCooltrainerF1EndBattleText
        # 	text_far _RockTunnelB1FCooltrainerF1EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FCooltrainerF1AfterBattleText
        # 	text_far _RockTunnelB1FCooltrainerF1AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FHiker1BattleText
        # 	text_far _RockTunnelB1FHiker1BattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FHiker1EndBattleText
        # 	text_far _RockTunnelB1FHiker1EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FHiker1AfterBattleText
        # 	text_far _RockTunnelB1FHiker1AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FSuperNerd1BattleText
        # 	text_far _RockTunnelB1FSuperNerd1BattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FSuperNerd1EndBattleText
        # 	text_far _RockTunnelB1FSuperNerd1EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FSuperNerd1AfterBattleText
        # 	text_far _RockTunnelB1FSuperNerd1AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FSuperNerd2BattleText
        # 	text_far _RockTunnelB1FSuperNerd2BattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FSuperNerd2EndBattleText
        # 	text_far _RockTunnelB1FSuperNerd2EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FSuperNerd2AfterBattleText
        # 	text_far _RockTunnelB1FSuperNerd2AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FHiker2BattleText
        # 	text_far _RockTunnelB1FHiker2BattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FHiker2EndBattleText
        # 	text_far _RockTunnelB1FHiker2EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FHiker2AfterBattleText
        # 	text_far _RockTunnelB1FHiker2AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FCooltrainerF2BattleText
        # 	text_far _RockTunnelB1FCooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FCooltrainerF2EndBattleText
        # 	text_far _RockTunnelB1FCooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FCooltrainerF2AfterBattleText
        # 	text_far _RockTunnelB1FCooltrainerF2AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FHiker3BattleText
        # 	text_far _RockTunnelB1FHiker3BattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FHiker3EndBattleText
        # 	text_far _RockTunnelB1FHiker3EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FHiker3AfterBattleText
        # 	text_far _RockTunnelB1FHiker3AfterBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FSuperNerd3BattleText
        # 	text_far _RockTunnelB1FSuperNerd3BattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FSuperNerd3EndBattleText
        # 	text_far _RockTunnelB1FSuperNerd3EndBattleText

        # 	text_end

        # 

        # LABEL: RockTunnelB1FSuperNerd3AfterBattleText
        # 	text_far _RockTunnelB1FSuperNerd3AfterBattleText

        # 	text_end


