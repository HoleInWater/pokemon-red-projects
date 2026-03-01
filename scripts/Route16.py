class Z80_scripts_Route16:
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
        # LABEL: Route16_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route16TrainerHeaders
        self.DE = Route16_ScriptPointers
        self.A = [wRoute16CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute16CurScript], a

        return
        # 

        # LABEL: Route16ResetScripts
        self.A = 0  #  SCRIPT_ROUTE16_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wRoute16CurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: Route16_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route16DefaultScript,                  SCRIPT_ROUTE16_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE16_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE16_END_BATTLE

        # 	dw_const Route16SnorlaxPostBattleScript,        SCRIPT_ROUTE16_SNORLAX_POST_BATTLE

        # 

        # LABEL: Route16DefaultScript
        # 	CheckEventHL EVENT_BEAT_ROUTE16_SNORLAX

        # Jump to nz, CheckFightingMapTrainers
        # 	CheckEventReuseHL EVENT_FIGHT_ROUTE16_SNORLAX

        # 	ResetEventReuseHL EVENT_FIGHT_ROUTE16_SNORLAX

        # Jump to z, CheckFightingMapTrainers
        self.A = TEXT_ROUTE16_SNORLAX_WOKE_UP
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = SNORLAX
        # 	ld [wCurOpponent], a

        self.A = 30
        # 	ld [wCurEnemyLevel], a

        self.A = HS_ROUTE_16_SNORLAX
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # self.UpdateSprites()
        self.A = SCRIPT_ROUTE16_SNORLAX_POST_BATTLE
        # 	ld [wRoute16CurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: Route16SnorlaxPostBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, Route16ResetScripts
        # self.UpdateSprites()
        self.A = [wBattleResult]
        # Compare A with $2
        # Jump to z, .caught
        self.A = TEXT_ROUTE16_SNORLAX_RETURNED_TO_MOUNTAINS
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .caught

        # 	SetEvent EVENT_BEAT_ROUTE16_SNORLAX

        # self.Delay3()
        self.A = SCRIPT_ROUTE16_DEFAULT
        # 	ld [wRoute16CurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: Route16_TextPointers
        # 	def_text_pointers

        # 	dw_const Route16Biker1Text,                     TEXT_ROUTE16_BIKER1

        # 	dw_const Route16Biker2Text,                     TEXT_ROUTE16_BIKER2

        # 	dw_const Route16Biker3Text,                     TEXT_ROUTE16_BIKER3

        # 	dw_const Route16Biker4Text,                     TEXT_ROUTE16_BIKER4

        # 	dw_const Route16Biker5Text,                     TEXT_ROUTE16_BIKER5

        # 	dw_const Route16Biker6Text,                     TEXT_ROUTE16_BIKER6

        # 	dw_const Route16SnorlaxText,                    TEXT_ROUTE16_SNORLAX

        # 	dw_const Route16CyclingRoadSignText,            TEXT_ROUTE16_CYCLING_ROAD_SIGN

        # 	dw_const Route16SignText,                       TEXT_ROUTE16_SIGN

        # 	dw_const Route16SnorlaxWokeUpText,              TEXT_ROUTE16_SNORLAX_WOKE_UP

        # 	dw_const Route16SnorlaxReturnedToMountainsText, TEXT_ROUTE16_SNORLAX_RETURNED_TO_MOUNTAINS

        # 

        # LABEL: Route16TrainerHeaders
        # 	def_trainers

        # LABEL: Route16TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_16_TRAINER_0, 3, Route16Biker1BattleText, Route16Biker1EndBattleText, Route16Biker1AfterBattleText

        # LABEL: Route16TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_16_TRAINER_1, 2, Route16Biker2BattleText, Route16Biker2EndBattleText, Route16Biker2AfterBattleText

        # LABEL: Route16TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_16_TRAINER_2, 2, Route16Biker3BattleText, Route16Biker3EndBattleText, Route16Biker3AfterBattleText

        # LABEL: Route16TrainerHeader3
        # 	trainer EVENT_BEAT_ROUTE_16_TRAINER_3, 2, Route16biker4BattleText, Route16Biker4EndBattleText, Route16Biker4AfterBattleText

        # LABEL: Route16TrainerHeader4
        # 	trainer EVENT_BEAT_ROUTE_16_TRAINER_4, 2, Route16Biker5BattleText, Route16Biker5EndBattleText, Route16Biker5AfterBattleText

        # LABEL: Route16TrainerHeader5
        # 	trainer EVENT_BEAT_ROUTE_16_TRAINER_5, 4, Route16Biker6BattleText, Route16Biker6EndBattleText, Route16Biker6AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route16Biker1Text
        # 	text_asm

        self.HL = Route16TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route16Biker1BattleText
        # 	text_far _Route16Biker1BattleText

        # 	text_end

        # 

        # LABEL: Route16Biker1EndBattleText
        # 	text_far _Route16Biker1EndBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker1AfterBattleText
        # 	text_far _Route16Biker1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker2Text
        # 	text_asm

        self.HL = Route16TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route16Biker2BattleText
        # 	text_far _Route16Biker2BattleText

        # 	text_end

        # 

        # LABEL: Route16Biker2EndBattleText
        # 	text_far _Route16Biker2EndBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker2AfterBattleText
        # 	text_far _Route16Biker2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker3Text
        # 	text_asm

        self.HL = Route16TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route16Biker3BattleText
        # 	text_far _Route16Biker3BattleText

        # 	text_end

        # 

        # LABEL: Route16Biker3EndBattleText
        # 	text_far _Route16Biker3EndBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker3AfterBattleText
        # 	text_far _Route16Biker3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker4Text
        # 	text_asm

        self.HL = Route16TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route16biker4BattleText
        # 	text_far _Route16biker4BattleText

        # 	text_end

        # 

        # LABEL: Route16Biker4EndBattleText
        # 	text_far _Route16Biker4EndBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker4AfterBattleText
        # 	text_far _Route16Biker4AfterBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker5Text
        # 	text_asm

        self.HL = Route16TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route16Biker5BattleText
        # 	text_far _Route16Biker5BattleText

        # 	text_end

        # 

        # LABEL: Route16Biker5EndBattleText
        # 	text_far _Route16Biker5EndBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker5AfterBattleText
        # 	text_far _Route16Biker5AfterBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker6Text
        # 	text_asm

        self.HL = Route16TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route16Biker6BattleText
        # 	text_far _Route16Biker6BattleText

        # 	text_end

        # 

        # LABEL: Route16Biker6EndBattleText
        # 	text_far _Route16Biker6EndBattleText

        # 	text_end

        # 

        # LABEL: Route16Biker6AfterBattleText
        # 	text_far _Route16Biker6AfterBattleText

        # 	text_end

        # 

        # LABEL: Route16SnorlaxText
        # 	text_far _Route16Text7

        # 	text_end

        # 

        # LABEL: Route16SnorlaxWokeUpText
        # 	text_far _Route16SnorlaxWokeUpText

        # 	text_end

        # 

        # LABEL: Route16SnorlaxReturnedToMountainsText
        # 	text_far _Route16SnorlaxReturnedToMountainsText

        # 	text_end

        # 

        # LABEL: Route16CyclingRoadSignText
        # 	text_far _Route16CyclingRoadSignText

        # 	text_end

        # 

        # LABEL: Route16SignText
        # 	text_far _Route16SignText

        # 	text_end


