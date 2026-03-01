class Z80_scripts_SSAnneB1FRooms:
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
        # LABEL: SSAnneB1FRooms_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = SSAnne10TrainerHeaders
        self.DE = SSAnneB1FRooms_ScriptPointers
        self.A = [wSSAnneB1FRoomsCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSSAnneB1FRoomsCurScript], a

        return
        # 

        # LABEL: SSAnneB1FRooms_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SSANNEB1FROOMS_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SSANNEB1FROOMS_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SSANNEB1FROOMS_END_BATTLE

        # 

        # LABEL: SSAnneB1FRooms_TextPointers
        # 	def_text_pointers

        # 	dw_const SSAnneB1FRoomsSailor1Text,   TEXT_SSANNEB1FROOMS_SAILOR1

        # 	dw_const SSAnneB1FRoomsSailor2Text,   TEXT_SSANNEB1FROOMS_SAILOR2

        # 	dw_const SSAnneB1FRoomsSailor3Text,   TEXT_SSANNEB1FROOMS_SAILOR3

        # 	dw_const SSAnneB1FRoomsSailor4Text,   TEXT_SSANNEB1FROOMS_SAILOR4

        # 	dw_const SSAnneB1FRoomsSailor5Text,   TEXT_SSANNEB1FROOMS_SAILOR5

        # 	dw_const SSAnneB1FRoomsFisherText,    TEXT_SSANNEB1FROOMS_FISHER

        # 	dw_const SSAnneB1FRoomsSuperNerdText, TEXT_SSANNEB1FROOMS_SUPER_NERD

        # 	dw_const SSAnneB1FRoomsMachokeText,   TEXT_SSANNEB1FROOMS_MACHOKE

        # 	dw_const PickUpItemText,              TEXT_SSANNEB1FROOMS_ETHER

        # 	dw_const PickUpItemText,              TEXT_SSANNEB1FROOMS_TM_REST

        # 	dw_const PickUpItemText,              TEXT_SSANNEB1FROOMS_MAX_POTION

        # 

        # LABEL: SSAnne10TrainerHeaders
        # 	def_trainers

        # LABEL: SSAnne10TrainerHeader0
        # 	trainer EVENT_BEAT_SS_ANNE_10_TRAINER_0, 2, SSAnneB1FRoomsSailor1BattleText, SSAnneB1FRoomsSailor1EndBattleText, SSAnneB1FRoomsSailor1AfterBattleText

        # LABEL: SSAnne10TrainerHeader1
        # 	trainer EVENT_BEAT_SS_ANNE_10_TRAINER_1, 3, SSAnneB1FRoomsSailor2BattleText, SSAnneB1FRoomsSailor2EndBattleText, SSAnneB1FRoomsSailor2AfterBattleText

        # LABEL: SSAnne10TrainerHeader2
        # 	trainer EVENT_BEAT_SS_ANNE_10_TRAINER_2, 2, SSAnneB1FRoomsSailor3BattleText, SSAnneB1FRoomsSailor3EndBattleText, SSAnneB1FRoomsSailor3AfterBattleText

        # LABEL: SSAnne10TrainerHeader3
        # 	trainer EVENT_BEAT_SS_ANNE_10_TRAINER_3, 2, SSAnneB1FRoomsSailor4BattleText, SSAnneB1FRoomsSailor4EndBattleText, SSAnneB1FRoomsSailor4AfterBattleText

        # LABEL: SSAnne10TrainerHeader4
        # 	trainer EVENT_BEAT_SS_ANNE_10_TRAINER_4, 2, SSAnneB1FRoomsSailor5BattleText, SSAnneB1FRoomsSailor5EndBattleText, SSAnneB1FRoomsSailor5AfterBattleText

        # LABEL: SSAnne10TrainerHeader5
        # 	trainer EVENT_BEAT_SS_ANNE_10_TRAINER_5, 3, SSAnneB1FRoomsFisherBattleText, SSAnneB1FRoomsFisherEndBattleText, SSAnneB1FRoomsFisherAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SSAnneB1FRoomsSailor1Text
        # 	text_asm

        self.HL = SSAnne10TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneB1FRoomsSailor2Text
        # 	text_asm

        self.HL = SSAnne10TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneB1FRoomsSailor3Text
        # 	text_asm

        self.HL = SSAnne10TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneB1FRoomsSailor4Text
        # 	text_asm

        self.HL = SSAnne10TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneB1FRoomsSailor5Text
        # 	text_asm

        self.HL = SSAnne10TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneB1FRoomsFisherText
        # 	text_asm

        self.HL = SSAnne10TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneB1FRoomsMachokeText
        # 	text_far _SSAnneB1FRoomsMachokeText

        # 	text_asm

        self.A = MACHOKE
        # self.PlayCry()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnneB1FRoomsSailor1BattleText
        # 	text_far _SSAnneB1FRoomsSailor1BattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor1EndBattleText
        # 	text_far _SSAnneB1FRoomsSailor1EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor1AfterBattleText
        # 	text_far _SSAnneB1FRoomsSailor1AfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor2BattleText
        # 	text_far _SSAnneB1FRoomsSailor2BattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor2EndBattleText
        # 	text_far _SSAnneB1FRoomsSailor2EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor2AfterBattleText
        # 	text_far _SSAnneB1FRoomsSailor2AfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor3BattleText
        # 	text_far _SSAnneB1FRoomsSailor3BattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor3EndBattleText
        # 	text_far _SSAnneB1FRoomsSailor3EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor3AfterBattleText
        # 	text_far _SSAnneB1FRoomsSailor3AfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor4BattleText
        # 	text_far _SSAnneB1FRoomsSailor4BattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor4EndBattleText
        # 	text_far _SSAnneB1FRoomsSailor4EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor4AfterBattleText
        # 	text_far _SSAnneB1FRoomsSailor4AfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor5BattleText
        # 	text_far _SSAnneB1FRoomsSailor5BattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor5EndBattleText
        # 	text_far _SSAnneB1FRoomsSailor5EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSailor5AfterBattleText
        # 	text_far _SSAnneB1FRoomsSailor5AfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsFisherBattleText
        # 	text_far _SSAnneB1FRoomsFisherBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsFisherEndBattleText
        # 	text_far _SSAnneB1FRoomsFisherEndBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsFisherAfterBattleText
        # 	text_far _SSAnneB1FRoomsFisherAfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnneB1FRoomsSuperNerdText
        # 	text_far _SSAnneB1FRoomsSuperNerdText

        # 	text_end


