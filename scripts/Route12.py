class Z80_scripts_Route12:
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
        # LABEL: Route12_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route12TrainerHeaders
        self.DE = Route12_ScriptPointers
        self.A = [wRoute12CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute12CurScript], a

        return
        # 

        # LABEL: Route12ResetScripts
        self.A = 0
        # 	ld [wJoyIgnore], a

        # 	ld [wRoute12CurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: Route12_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route12DefaultScript,                  SCRIPT_ROUTE12_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE12_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE12_END_BATTLE

        # 	dw_const Route12SnorlaxPostBattleScript,        SCRIPT_ROUTE12_SNORLAX_POST_BATTLE

        # 

        # LABEL: Route12DefaultScript
        # 	CheckEventHL EVENT_BEAT_ROUTE12_SNORLAX

        # Jump to nz, CheckFightingMapTrainers
        # 	CheckEventReuseHL EVENT_FIGHT_ROUTE12_SNORLAX

        # 	ResetEventReuseHL EVENT_FIGHT_ROUTE12_SNORLAX

        # Jump to z, CheckFightingMapTrainers
        self.A = TEXT_ROUTE12_SNORLAX_WOKE_UP
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SNORLAX
        # 	ld [wCurOpponent], a

        self.A = 30
        # 	ld [wCurEnemyLevel], a

        self.A = HS_ROUTE_12_SNORLAX
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.A = SCRIPT_ROUTE12_SNORLAX_POST_BATTLE
        # 	ld [wRoute12CurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: Route12SnorlaxPostBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, Route12ResetScripts
        # self.UpdateSprites()
        self.A = [wBattleResult]
        # Compare A with $2
        # Jump to z, .caught_snorlax
        self.A = TEXT_ROUTE12_SNORLAX_CALMED_DOWN
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .caught_snorlax

        # 	SetEvent EVENT_BEAT_ROUTE12_SNORLAX

        # self.Delay3()
        self.A = SCRIPT_ROUTE12_DEFAULT
        # 	ld [wRoute12CurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: Route12_TextPointers
        # 	def_text_pointers

        # 	dw_const Route12SnorlaxText,           TEXT_ROUTE12_SNORLAX

        # 	dw_const Route12Fisher1Text,           TEXT_ROUTE12_FISHER1

        # 	dw_const Route12Fisher2Text,           TEXT_ROUTE12_FISHER2

        # 	dw_const Route12CooltrainerMText,      TEXT_ROUTE12_COOLTRAINER_M

        # 	dw_const Route12SuperNerdText,         TEXT_ROUTE12_SUPER_NERD

        # 	dw_const Route12Fisher3Text,           TEXT_ROUTE12_FISHER3

        # 	dw_const Route12Fisher4Text,           TEXT_ROUTE12_FISHER4

        # 	dw_const Route12Fisher5Text,           TEXT_ROUTE12_FISHER5

        # 	dw_const PickUpItemText,               TEXT_ROUTE12_TM_PAY_DAY

        # 	dw_const PickUpItemText,               TEXT_ROUTE12_IRON

        # 	dw_const Route12SignText,              TEXT_ROUTE12_SIGN

        # 	dw_const Route12SportFishingSignText,  TEXT_ROUTE12_SPORT_FISHING_SIGN

        # 	dw_const Route12SnorlaxWokeUpText,     TEXT_ROUTE12_SNORLAX_WOKE_UP

        # 	dw_const Route12SnorlaxCalmedDownText, TEXT_ROUTE12_SNORLAX_CALMED_DOWN

        # 

        # LABEL: Route12TrainerHeaders
        # 	def_trainers 2

        # LABEL: Route12TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_12_TRAINER_0, 4, Route12Fisher1BattleText, Route12Fisher1EndBattleText, Route12Fisher1AfterBattleText

        # LABEL: Route12TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_12_TRAINER_1, 4, Route12Fisher2BattleText, Route12Fisher2EndBattleText, Route12Fisher2AfterBattleText

        # LABEL: Route12TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_12_TRAINER_2, 4, Route12CooltrainerMBattleText, Route12CooltrainerMEndBattleText, Route12CooltrainerMAfterBattleText

        # LABEL: Route12TrainerHeader3
        # 	trainer EVENT_BEAT_ROUTE_12_TRAINER_3, 4, Route12SuperNerdBattleText, Route12SuperNerdEndBattleText, Route12SuperNerdAfterBattleText

        # LABEL: Route12TrainerHeader4
        # 	trainer EVENT_BEAT_ROUTE_12_TRAINER_4, 4, Route12Fisher3BattleText, Route12Fisher3EndBattleText, Route12Fisher3AfterBattleText

        # LABEL: Route12TrainerHeader5
        # 	trainer EVENT_BEAT_ROUTE_12_TRAINER_5, 4, Route12Fisher4BattleText, Route12Fisher4EndBattleText, Route12Fisher4AfterBattleText

        # LABEL: Route12TrainerHeader6
        # 	trainer EVENT_BEAT_ROUTE_12_TRAINER_6, 1, Route12Fisher5BattleText, Route12Fisher5EndBattleText, Route12Fisher5AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route12SnorlaxText
        # 	text_far _Route12SnorlaxText

        # 	text_end

        # 

        # LABEL: Route12SnorlaxWokeUpText
        # 	text_far _Route12SnorlaxWokeUpText

        # 	text_end

        # 

        # LABEL: Route12SnorlaxCalmedDownText
        # 	text_far _Route12SnorlaxCalmedDownText

        # 	text_end

        # 

        # LABEL: Route12Fisher1Text
        # 	text_asm

        self.HL = Route12TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route12Fisher1BattleText
        # 	text_far _Route12Fisher1BattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher1EndBattleText
        # 	text_far _Route12Fisher1EndBattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher1AfterBattleText
        # 	text_far _Route12Fisher1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher2Text
        # 	text_asm

        self.HL = Route12TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route12Fisher2BattleText
        # 	text_far _Route12Fisher2BattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher2EndBattleText
        # 	text_far _Route12Fisher2EndBattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher2AfterBattleText
        # 	text_far _Route12Fisher2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route12CooltrainerMText
        # 	text_asm

        self.HL = Route12TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route12CooltrainerMBattleText
        # 	text_far _Route12CooltrainerMBattleText

        # 	text_end

        # 

        # LABEL: Route12CooltrainerMEndBattleText
        # 	text_far _Route12CooltrainerMEndBattleText

        # 	text_end

        # 

        # LABEL: Route12CooltrainerMAfterBattleText
        # 	text_far _Route12CooltrainerMAfterBattleText

        # 	text_end

        # 

        # LABEL: Route12SuperNerdText
        # 	text_asm

        self.HL = Route12TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route12SuperNerdBattleText
        # 	text_far _Route12SuperNerdBattleText

        # 	text_end

        # 

        # LABEL: Route12SuperNerdEndBattleText
        # 	text_far _Route12SuperNerdEndBattleText

        # 	text_end

        # 

        # LABEL: Route12SuperNerdAfterBattleText
        # 	text_far _Route12SuperNerdAfterBattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher3Text
        # 	text_asm

        self.HL = Route12TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route12Fisher3BattleText
        # 	text_far _Route12Fisher3BattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher3EndBattleText
        # 	text_far _Route12Fisher3EndBattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher3AfterBattleText
        # 	text_far _Route12Fisher3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher4Text
        # 	text_asm

        self.HL = Route12TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route12Fisher4BattleText
        # 	text_far _Route12Fisher4BattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher4EndBattleText
        # 	text_far _Route12Fisher4EndBattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher4AfterBattleText
        # 	text_far _Route12Fisher4AfterBattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher5Text
        # 	text_asm

        self.HL = Route12TrainerHeader6
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route12Fisher5BattleText
        # 	text_far _Route12Fisher5BattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher5EndBattleText
        # 	text_far _Route12Fisher5EndBattleText

        # 	text_end

        # 

        # LABEL: Route12Fisher5AfterBattleText
        # 	text_far _Route12Fisher5AfterBattleText

        # 	text_end

        # 

        # LABEL: Route12SignText
        # 	text_far _Route12SignText

        # 	text_end

        # 

        # LABEL: Route12SportFishingSignText
        # 	text_far _Route12SportFishingSignText

        # 	text_end


