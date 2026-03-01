class Z80_scripts_Route25:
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
        # LABEL: Route25_Script
        # self.Route25ShowHideBillScript()
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route25TrainerHeaders
        self.DE = Route25_ScriptPointers
        self.A = [wRoute25CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute25CurScript], a

        return
        # 

        # LABEL: Route25ShowHideBillScript
        self.HL = wCurrentMapScriptFlags
        # 	bit BIT_CUR_MAP_LOADED_2, [hl]

        # 	res BIT_CUR_MAP_LOADED_2, [hl]

        # 	ret z

        # 	CheckEventHL EVENT_LEFT_BILLS_HOUSE_AFTER_HELPING

        # 	ret nz

        # 	CheckEventReuseHL EVENT_MET_BILL_2

        # Jump to nz, .met_bill
        # 	ResetEventReuseHL EVENT_BILL_SAID_USE_CELL_SEPARATOR

        self.A = HS_BILL_POKEMON
        # 	ld [wMissableObjectIndex], a

        # 	predef_jump ShowObject

        # .met_bill

        # 	CheckEventAfterBranchReuseHL EVENT_GOT_SS_TICKET, EVENT_MET_BILL_2

        # 	ret z

        # 	SetEventReuseHL EVENT_LEFT_BILLS_HOUSE_AFTER_HELPING

        self.A = HS_NUGGET_BRIDGE_GUY
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_BILL_1
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = HS_BILL_2
        # 	ld [wMissableObjectIndex], a

        # 	predef_jump ShowObject

        # 

        # LABEL: Route25_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_ROUTE25_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE25_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE25_END_BATTLE

        # 

        # LABEL: Route25_TextPointers
        # 	def_text_pointers

        # 	dw_const Route25Youngster1Text,    TEXT_ROUTE25_YOUNGSTER1

        # 	dw_const Route25Youngster2Text,    TEXT_ROUTE25_YOUNGSTER2

        # 	dw_const Route25CooltrainerMText,  TEXT_ROUTE25_COOLTRAINER_M

        # 	dw_const Route25CooltrainerF1Text, TEXT_ROUTE25_COOLTRAINER_F1

        # 	dw_const Route25Youngster3Text,    TEXT_ROUTE25_YOUNGSTER3

        # 	dw_const Route25CooltrainerF2Text, TEXT_ROUTE25_COOLTRAINER_F2

        # 	dw_const Route25Hiker1Text,        TEXT_ROUTE25_HIKER1

        # 	dw_const Route25Hiker2Text,        TEXT_ROUTE25_HIKER2

        # 	dw_const Route25Hiker3Text,        TEXT_ROUTE25_HIKER3

        # 	dw_const PickUpItemText,           TEXT_ROUTE25_TM_SEISMIC_TOSS

        # 	dw_const Route25BillSignText,      TEXT_ROUTE25_BILL_SIGN

        # 

        # LABEL: Route25TrainerHeaders
        # 	def_trainers

        # LABEL: Route25TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_25_TRAINER_0, 2, Route25Youngster1BattleText, Route25Youngster1EndBattleText, Route25Youngster1AfterBattleText

        # LABEL: Route25TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_25_TRAINER_1, 3, Route25Youngster2BattleText, Route25Youngster2EndBattleText, Route25Youngster2AfterBattleText

        # LABEL: Route25TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_25_TRAINER_2, 3, Route25CooltrainerMBattleText, Route25CooltrainerMEndBattleText, Route25CooltrainerMAfterBattleText

        # LABEL: Route25TrainerHeader3
        # 	trainer EVENT_BEAT_ROUTE_25_TRAINER_3, 2, Route25CooltrainerF1BattleText, Route25CooltrainerF1EndBattleText, Route25CooltrainerF1AfterBattleText

        # LABEL: Route25TrainerHeader4
        # 	trainer EVENT_BEAT_ROUTE_25_TRAINER_4, 4, Route25Youngster3BattleText, Route25Youngster3EndBattleText, Route25Youngster3AfterBattleText

        # LABEL: Route25TrainerHeader5
        # 	trainer EVENT_BEAT_ROUTE_25_TRAINER_5, 4, Route25CooltrainerF2BattleText, Route25CooltrainerF2EndBattleText, Route25CooltrainerF2AfterBattleText

        # LABEL: Route25TrainerHeader6
        # 	trainer EVENT_BEAT_ROUTE_25_TRAINER_6, 3, Route25Hiker1BattleText, Route25Hiker1EndBattleText, Route25Hiker1AfterBattleText

        # LABEL: Route25TrainerHeader7
        # 	trainer EVENT_BEAT_ROUTE_25_TRAINER_7, 2, Route25Hiker2BattleText, Route25Hiker2EndBattleText, Route25Hiker2AfterBattleText

        # LABEL: Route25TrainerHeader8
        # 	trainer EVENT_BEAT_ROUTE_25_TRAINER_8, 2, Route25Hiker3BattleText, Route25Hiker3EndBattleText, Route25Hiker3AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route25Youngster1Text
        # 	text_asm

        self.HL = Route25TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route25Youngster2Text
        # 	text_asm

        self.HL = Route25TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route25CooltrainerMText
        # 	text_asm

        self.HL = Route25TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route25CooltrainerF1Text
        # 	text_asm

        self.HL = Route25TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route25Youngster3Text
        # 	text_asm

        self.HL = Route25TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route25CooltrainerF2Text
        # 	text_asm

        self.HL = Route25TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route25Hiker1Text
        # 	text_asm

        self.HL = Route25TrainerHeader6
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route25Hiker2Text
        # 	text_asm

        self.HL = Route25TrainerHeader7
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route25Hiker3Text
        # 	text_asm

        self.HL = Route25TrainerHeader8
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route25Youngster1BattleText
        # 	text_far _Route25Youngster1BattleText

        # 	text_end

        # 

        # LABEL: Route25Youngster1EndBattleText
        # 	text_far _Route25Youngster1EndBattleText

        # 	text_end

        # 

        # LABEL: Route25Youngster1AfterBattleText
        # 	text_far _Route25Youngster1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route25Youngster2BattleText
        # 	text_far _Route25Youngster2BattleText

        # 	text_end

        # 

        # LABEL: Route25Youngster2EndBattleText
        # 	text_far _Route25Youngster2EndBattleText

        # 	text_end

        # 

        # LABEL: Route25Youngster2AfterBattleText
        # 	text_far _Route25Youngster2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route25CooltrainerMBattleText
        # 	text_far _Route25CooltrainerMBattleText

        # 	text_end

        # 

        # LABEL: Route25CooltrainerMEndBattleText
        # 	text_far _Route25CooltrainerMEndBattleText

        # 	text_end

        # 

        # LABEL: Route25CooltrainerMAfterBattleText
        # 	text_far _Route25CooltrainerMAfterBattleText

        # 	text_end

        # 

        # LABEL: Route25CooltrainerF1BattleText
        # 	text_far _Route25CooltrainerF1BattleText

        # 	text_end

        # 

        # LABEL: Route25CooltrainerF1EndBattleText
        # 	text_far _Route25CooltrainerF1EndBattleText

        # 	text_end

        # 

        # LABEL: Route25CooltrainerF1AfterBattleText
        # 	text_far _Route25CooltrainerF1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route25Youngster3BattleText
        # 	text_far _Route25Youngster3BattleText

        # 	text_end

        # 

        # LABEL: Route25Youngster3EndBattleText
        # 	text_far _Route25Youngster3EndBattleText

        # 	text_end

        # 

        # LABEL: Route25Youngster3AfterBattleText
        # 	text_far _Route25Youngster3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route25CooltrainerF2BattleText
        # 	text_far _Route25CooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: Route25CooltrainerF2EndBattleText
        # 	text_far _Route25CooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: Route25CooltrainerF2AfterBattleText
        # 	text_far _Route25CooltrainerF2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route25Hiker1BattleText
        # 	text_far _Route25Hiker1BattleText

        # 	text_end

        # 

        # LABEL: Route25Hiker1EndBattleText
        # 	text_far _Route25Hiker1EndBattleText

        # 	text_end

        # 

        # LABEL: Route25Hiker1AfterBattleText
        # 	text_far _Route25Hiker1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route25Hiker2BattleText
        # 	text_far _Route25Hiker2BattleText

        # 	text_end

        # 

        # LABEL: Route25Hiker2EndBattleText
        # 	text_far _Route25Hiker2EndBattleText

        # 	text_end

        # 

        # LABEL: Route25Hiker2AfterBattleText
        # 	text_far _Route25Hiker2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route25Hiker3BattleText
        # 	text_far _Route25Hiker3BattleText

        # 	text_end

        # 

        # LABEL: Route25Hiker3EndBattleText
        # 	text_far _Route25Hiker3EndBattleText

        # 	text_end

        # 

        # LABEL: Route25Hiker3AfterBattleText
        # 	text_far _Route25Hiker3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route25BillSignText
        # 	text_far _Route25BillSignText

        # 	text_end


