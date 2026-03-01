class Z80_scripts_SSAnne2FRooms:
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
        # LABEL: SSAnne2FRooms_Script
        self.A = 1 << BIT_NO_AUTO_TEXT_BOX
        # 	ld [wAutoTextBoxDrawingControl], a

        self.A = 0
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = SSAnne9TrainerHeaders
        self.DE = SSAnne2FRooms_ScriptPointers
        self.A = [wSSAnne2FRoomsCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSSAnne2FRoomsCurScript], a

        return
        # 

        # LABEL: SSAnne2FRooms_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SSANNE2FROOMS_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SSANNE2FROOMS_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SSANNE2FROOMS_END_BATTLE

        # 

        # LABEL: SSAnne2FRooms_TextPointers
        # 	def_text_pointers

        # 	dw_const SSAnne2FRoomsGentleman1Text,   TEXT_SSANNE2FROOMS_GENTLEMAN1

        # 	dw_const SSAnne2FRoomsFisherText,       TEXT_SSANNE2FROOMS_FISHER

        # 	dw_const SSAnne2FRoomsGentleman2Text,   TEXT_SSANNE2FROOMS_GENTLEMAN2

        # 	dw_const SSAnne2FRoomsCooltrainerFText, TEXT_SSANNE2FROOMS_COOLTRAINER_F

        # 	dw_const SSAnne2FRoomsGentleman3Text,   TEXT_SSANNE2FROOMS_GENTLEMAN3

        # 	dw_const PickUpItemText,                TEXT_SSANNE2FROOMS_MAX_ETHER

        # 	dw_const SSAnne2FRoomsGentleman4Text,   TEXT_SSANNE2FROOMS_GENTLEMAN4

        # 	dw_const SSAnne2FRoomsGrampsText,       TEXT_SSANNE2FROOMS_GRAMPS

        # 	dw_const PickUpItemText,                TEXT_SSANNE2FROOMS_RARE_CANDY

        # 	dw_const SSAnne2FRoomsGentleman5Text,   TEXT_SSANNE2FROOMS_GENTLEMAN5

        # 	dw_const SSAnne2FRoomsLittleBoyText,    TEXT_SSANNE2FROOMS_LITTLE_BOY

        # 	dw_const SSAnne2FRoomsBrunetteGirlText, TEXT_SSANNE2FROOMS_BRUNETTE_GIRL

        # 	dw_const SSAnne2FRoomsBeautyText,       TEXT_SSANNE2FROOMS_BEAUTY

        # 

        # LABEL: SSAnne9TrainerHeaders
        # 	def_trainers

        # LABEL: SSAnne9TrainerHeader0
        # 	trainer EVENT_BEAT_SS_ANNE_9_TRAINER_0, 2, SSAnne2FRoomsGentleman1BattleText, SSAnne2FRoomsGentleman1EndBattleText, SSAnne2FRoomsGentleman1AfterBattleText

        # LABEL: SSAnne9TrainerHeader1
        # 	trainer EVENT_BEAT_SS_ANNE_9_TRAINER_1, 3, SSAnne2FRoomsFisherBattleText, SSAnne2FRoomsFisherEndBattleText, SSAnne2FRoomsFisherAfterBattleText

        # LABEL: SSAnne9TrainerHeader2
        # 	trainer EVENT_BEAT_SS_ANNE_9_TRAINER_2, 3, SSAnne2FRoomsGentleman2BattleText, SSAnne2FRoomsGentleman2EndBattleText, SSAnne2FRoomsGentleman2AfterBattleText

        # LABEL: SSAnne9TrainerHeader3
        # 	trainer EVENT_BEAT_SS_ANNE_9_TRAINER_3, 2, SSAnne2FRoomsCooltrainerFBattleText, SSAnne2FRoomsCooltrainerFEndBattleText, SSAnne2FRoomsCooltrainerFAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SSAnne2FRoomsGentleman1Text
        # 	text_asm

        self.HL = SSAnne9TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnne2FRoomsFisherText
        # 	text_asm

        self.HL = SSAnne9TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnne2FRoomsGentleman2Text
        # 	text_asm

        self.HL = SSAnne9TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnne2FRoomsCooltrainerFText
        # 	text_asm

        self.HL = SSAnne9TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnne2FRoomsGentleman3Text
        # 	text_asm

        # self.SaveScreenTilesToBuffer1()
        self.HL = .Text
        # self.PrintText()
        # self.LoadScreenTilesFromBuffer1()
        self.A = SNORLAX
        # self.DisplayPokedex()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SSAnne2FRoomsGentleman3Text

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsGentleman4Text
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SSAnne2FRoomsGentleman4Text

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsGrampsText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SSAnne2FRoomsGrampsText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsGentleman5Text
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SSAnne2FRoomsGentleman5Text

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsLittleBoyText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SSAnne2FRoomsLittleBoyText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsBrunetteGirlText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SSAnne2FRoomsBrunetteGirlText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsBeautyText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _SSAnne2FRoomsBeautyText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsGentleman1BattleText
        # 	text_far _SSAnne2FRoomsGentleman1BattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsGentleman1EndBattleText
        # 	text_far _SSAnne2FRoomsGentleman1EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsGentleman1AfterBattleText
        # 	text_far _SSAnne2FRoomsGentleman1AfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsFisherBattleText
        # 	text_far _SSAnne2FRoomsFisherBattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsFisherEndBattleText
        # 	text_far _SSAnne2FRoomsFisherEndBattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsFisherAfterBattleText
        # 	text_far _SSAnne2FRoomsFisherAfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsGentleman2BattleText
        # 	text_far _SSAnne2FRoomsGentleman2BattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsGentleman2EndBattleText
        # 	text_far _SSAnne2FRoomsGentleman2EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsGentleman2AfterBattleText
        # 	text_far _SSAnne2FRoomsGentleman2AfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsCooltrainerFBattleText
        # 	text_far _SSAnne2FRoomsCooltrainerFBattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsCooltrainerFEndBattleText
        # 	text_far _SSAnne2FRoomsCooltrainerFEndBattleText

        # 	text_end

        # 

        # LABEL: SSAnne2FRoomsCooltrainerFAfterBattleText
        # 	text_far _SSAnne2FRoomsCooltrainerFAfterBattleText

        # 	text_end


