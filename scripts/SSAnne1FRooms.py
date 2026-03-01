class Z80_scripts_SSAnne1FRooms:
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
        # LABEL: SSAnne1FRooms_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = SSAnne8TrainerHeaders
        self.DE = SSAnne1FRooms_ScriptPointers
        self.A = [wSSAnne1FRoomsCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wSSAnne1FRoomsCurScript], a

        return
        # 

        # LABEL: SSAnne1FRooms_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_SSANNE1FROOMS_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_SSANNE1FROOMS_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_SSANNE1FROOMS_END_BATTLE

        # 

        # LABEL: SSAnne1FRooms_TextPointers
        # 	def_text_pointers

        # 	dw_const SSAnne1FRoomsGentleman1Text,    TEXT_SSANNE1FROOMS_GENTLEMAN1

        # 	dw_const SSAnne1FRoomsGentleman2Text,    TEXT_SSANNE1FROOMS_GENTLEMAN2

        # 	dw_const SSAnne1FRoomsYoungsterText,     TEXT_SSANNE1FROOMS_YOUNGSTER

        # 	dw_const SSAnne1FRoomsCooltrainerFText,  TEXT_SSANNE1FROOMS_COOLTRAINER_F

        # 	dw_const SSAnne1FRoomsGirl1Text,         TEXT_SSANNE1FROOMS_GIRL1

        # 	dw_const SSAnne1FRoomsMiddleAgedManText, TEXT_SSANNE1FROOMS_MIDDLE_AGED_MAN

        # 	dw_const SSAnne1FRoomsLittleGirlText,    TEXT_SSANNE1FROOMS_LITTLE_GIRL

        # 	dw_const SSAnne1FRoomsWigglytuffText,    TEXT_SSANNE1FROOMS_WIGGLYTUFF

        # 	dw_const SSAnne1FRoomsGirl2Text,         TEXT_SSANNE1FROOMS_GIRL2

        # 	dw_const PickUpItemText,                 TEXT_SSANNE1FROOMS_TM_BODY_SLAM

        # 	dw_const SSAnne1FRoomsGentleman3Text,    TEXT_SSANNE1FROOMS_GENTLEMAN3

        # 

        # LABEL: SSAnne8TrainerHeaders
        # 	def_trainers

        # LABEL: SSAnne8TrainerHeader0
        # 	trainer EVENT_BEAT_SS_ANNE_8_TRAINER_0, 2, SSAnne1FRoomsGentleman1BattleText, SSAnne1FRoomsGentleman1EndBattleText, SSAnne1FRoomsGentleman1AfterBattleText

        # LABEL: SSAnne8TrainerHeader1
        # 	trainer EVENT_BEAT_SS_ANNE_8_TRAINER_1, 3, SSAnne1FRoomsGentleman2BattleText, SSAnne1FRoomsGentleman2EndBattleText, SSAnne1FRoomsGentleman2AfterBattleText

        # LABEL: SSAnne8TrainerHeader2
        # 	trainer EVENT_BEAT_SS_ANNE_8_TRAINER_2, 2, SSAnne1FRoomsYoungsterBattleText, SSAnne1FRoomsYoungsterEndBattleText, SSAnne1FRoomsYoungsterAfterBattleText

        # LABEL: SSAnne8TrainerHeader3
        # 	trainer EVENT_BEAT_SS_ANNE_8_TRAINER_3, 2, SSAnne1FRoomsCooltrainerFBattleText, SSAnne1FRoomsCooltrainerFEndBattleText, SSAnne1FRoomsCooltrainerFAfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: SSAnne1FRoomsGentleman1Text
        # 	text_asm

        self.HL = SSAnne8TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnne1FRoomsGentleman2Text
        # 	text_asm

        self.HL = SSAnne8TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnne1FRoomsYoungsterText
        # 	text_asm

        self.HL = SSAnne8TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnne1FRoomsCooltrainerFText
        # 	text_asm

        self.HL = SSAnne8TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnne1FRoomsWigglytuffText
        # 	text_far _SSAnne1FRoomsWigglytuffText

        # 	text_asm

        self.A = WIGGLYTUFF
        # self.PlayCry()
        # Jump to TextScriptEnd
        # 

        # LABEL: SSAnne1FRoomsGentleman1BattleText
        # 	text_far _SSAnne1FRoomsGentleman1BattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsGentleman1EndBattleText
        # 	text_far _SSAnne1FRoomsGentleman1EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsGentleman1AfterBattleText
        # 	text_far _SSAnne1FRoomsGentleman1AfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsGentleman2BattleText
        # 	text_far _SSAnne1FRoomsGentleman2BattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsGentleman2EndBattleText
        # 	text_far _SSAnne1FRoomsGentleman2EndBattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsGentleman2AfterBattleText
        # 	text_far _SSAnne1FRoomsGentleman2AfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsYoungsterBattleText
        # 	text_far _SSAnne1FRoomsYoungsterBattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsYoungsterEndBattleText
        # 	text_far _SSAnne1FRoomsYoungsterEndBattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsYoungsterAfterBattleText
        # 	text_far _SSAnne1FRoomsYoungsterAfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsCooltrainerFBattleText
        # 	text_far _SSAnne1FRoomsCooltrainerFBattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsCooltrainerFEndBattleText
        # 	text_far _SSAnne1FRoomsCooltrainerFEndBattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsCooltrainerFAfterBattleText
        # 	text_far _SSAnne1FRoomsCooltrainerFAfterBattleText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsGirl1Text
        # 	text_far _SSAnne1FRoomsGirl1Text

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsMiddleAgedManText
        # 	text_far _SSAnne1FRoomsMiddleAgedManText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsLittleGirlText
        # 	text_far _SSAnne1FRoomsLittleGirlText

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsGirl2Text
        # 	text_far _SSAnne1FRoomsGirl2Text

        # 	text_end

        # 

        # LABEL: SSAnne1FRoomsGentleman3Text
        # 	text_far _SSAnne1FRoomsGentleman3Text

        # 	text_end


