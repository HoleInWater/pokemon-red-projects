class Z80_scripts_Route24:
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
        # LABEL: Route24_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = Route24TrainerHeaders
        self.DE = Route24_ScriptPointers
        self.A = [wRoute24CurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wRoute24CurScript], a

        return
        # 

        # LABEL: Route24SetDefaultScript
        self.A = 0  #  SCRIPT_ROUTE24_DEFAULT
        # 	ld [wJoyIgnore], a

        # 	ld [wRoute24CurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: Route24_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Route24DefaultScript,                  SCRIPT_ROUTE24_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_ROUTE24_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_ROUTE24_END_BATTLE

        # 	dw_const Route24AfterRocketBattleScript,        SCRIPT_ROUTE24_AFTER_ROCKET_BATTLE

        # 	dw_const Route24PlayerMovingScript,             SCRIPT_ROUTE24_PLAYER_MOVING

        # 

        # LABEL: Route24DefaultScript
        # 	CheckEvent EVENT_GOT_NUGGET

        # Jump to nz, CheckFightingMapTrainers
        self.HL = .PlayerCoordsArray
        # self.ArePlayerCoordsInArray()
        # Jump to nc, CheckFightingMapTrainers
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = TEXT_ROUTE24_COOLTRAINER_M1
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # 	CheckAndResetEvent EVENT_NUGGET_REWARD_AVAILABLE

        # 	ret z

        self.A = PAD_DOWN
        # 	ld [wSimulatedJoypadStatesEnd], a

        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        # self.StartSimulatingJoypadStates()
        self.A = SCRIPT_ROUTE24_PLAYER_MOVING
        # 	ld [wRoute24CurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: .PlayerCoordsArray
        # 	dbmapcoord 10, 15

        # 	db -1 ; end

        # 

        # LABEL: Route24PlayerMovingScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        # 	ret nz

        # self.Delay3()
        self.A = SCRIPT_ROUTE24_DEFAULT
        # 	ld [wRoute24CurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: Route24AfterRocketBattleScript
        self.A = [wIsInBattle]
        # Compare A with $ff
        # Jump to z, Route24SetDefaultScript
        # self.UpdateSprites()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	SetEvent EVENT_BEAT_ROUTE24_ROCKET

        self.A = TEXT_ROUTE24_COOLTRAINER_M1
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_ROUTE24_DEFAULT
        # 	ld [wRoute24CurScript], a

        # 	ld [wCurMapScript], a

        return
        # 

        # LABEL: Route24_TextPointers
        # 	def_text_pointers

        # 	dw_const Route24CooltrainerM1Text, TEXT_ROUTE24_COOLTRAINER_M1

        # 	dw_const Route24CooltrainerM2Text, TEXT_ROUTE24_COOLTRAINER_M2

        # 	dw_const Route24CooltrainerM3Text, TEXT_ROUTE24_COOLTRAINER_M3

        # 	dw_const Route24CooltrainerF1Text, TEXT_ROUTE24_COOLTRAINER_F1

        # 	dw_const Route24Youngster1Text,    TEXT_ROUTE24_YOUNGSTER1

        # 	dw_const Route24CooltrainerF2Text, TEXT_ROUTE24_COOLTRAINER_F2

        # 	dw_const Route24Youngster2Text,    TEXT_ROUTE24_YOUNGSTER2

        # 	dw_const PickUpItemText,           TEXT_ROUTE24_TM_THUNDER_WAVE

        # 

        # LABEL: Route24TrainerHeaders
        # 	def_trainers 2

        # LABEL: Route24TrainerHeader0
        # 	trainer EVENT_BEAT_ROUTE_24_TRAINER_0, 4, Route24CooltrainerM2BattleText, Route24CooltrainerM2EndBattleText, Route24CooltrainerM2AfterBattleText

        # LABEL: Route24TrainerHeader1
        # 	trainer EVENT_BEAT_ROUTE_24_TRAINER_1, 1, Route24CooltrainerM3BattleText, Route24CooltrainerM3EndBattleText, Route24CooltrainerM3AfterBattleText

        # LABEL: Route24TrainerHeader2
        # 	trainer EVENT_BEAT_ROUTE_24_TRAINER_2, 1, Route24CooltrainerF1BattleText, Route24CooltrainerF1EndBattleText, Route24CooltrainerF1AfterBattleText

        # LABEL: Route24TrainerHeader3
        # 	trainer EVENT_BEAT_ROUTE_24_TRAINER_3, 1, Route24Youngster1BattleText, Route24Youngster1EndBattleText, Route24Youngster1AfterBattleText

        # LABEL: Route24TrainerHeader4
        # 	trainer EVENT_BEAT_ROUTE_24_TRAINER_4, 1, Route24CooltrainerF2BattleText, Route24CooltrainerF2EndBattleText, Route24CooltrainerF2AfterBattleText

        # LABEL: Route24TrainerHeader5
        # 	trainer EVENT_BEAT_ROUTE_24_TRAINER_5, 1, Route24Youngster2BattleText, Route24Youngster2EndBattleText, Route24Youngster2AfterBattleText

        # 	db -1 ; end

        # 

        # LABEL: Route24CooltrainerM1Text
        # 	text_asm

        # 	ResetEvent EVENT_NUGGET_REWARD_AVAILABLE

        # 	CheckEvent EVENT_GOT_NUGGET

        # Jump to nz, .got_item
        self.HL = .YouBeatOurContestText
        # self.PrintText()
        # 	lb bc, NUGGET, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        # 	SetEvent EVENT_GOT_NUGGET

        self.HL = .ReceivedNuggetText
        # self.PrintText()
        self.HL = .JoinTeamRocketText
        # self.PrintText()
        self.HL = wStatusFlags3
        # 	set BIT_TALKED_TO_TRAINER, [hl]

        # 	set BIT_PRINT_END_BATTLE_TEXT, [hl]

        self.HL = .DefeatedText
        self.DE = .DefeatedText
        # self.SaveEndBattleTextPointers()
        # 	ldh a, [hSpriteIndex]

        # 	ld [wSpriteIndex], a

        # self.EngageMapTrainer()
        # self.InitBattleEnemyParameters()
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = SCRIPT_ROUTE24_AFTER_ROCKET_BATTLE
        # 	ld [wRoute24CurScript], a

        # 	ld [wCurMapScript], a

        # Jump to TextScriptEnd
        # .got_item

        self.HL = .YouCouldBecomeATopLeaderText
        # self.PrintText()
        # Jump to TextScriptEnd
        # .bag_full

        self.HL = .NoRoomText
        # self.PrintText()
        # 	SetEvent EVENT_NUGGET_REWARD_AVAILABLE

        # Jump to TextScriptEnd
        # 

        # LABEL: .YouBeatOurContestText
        # 	text_far _Route24CooltrainerM1YouBeatOurContestText

        # 	sound_get_item_1

        # 	text_far _Route24CooltrainerM1YouJustEarnedAPrizeText

        # 	text_end

        # 

        # LABEL: .ReceivedNuggetText
        # 	text_far _Route24CooltrainerM1ReceivedNuggetText

        # 	sound_get_item_1

        # 	text_promptbutton

        # 	text_end

        # 

        # LABEL: .NoRoomText
        # 	text_far _Route24CooltrainerM1NoRoomText

        # 	text_end

        # 

        # LABEL: .JoinTeamRocketText
        # 	text_far _Route24CooltrainerM1JoinTeamRocketText

        # 	text_end

        # 

        # LABEL: .DefeatedText
        # 	text_far _Route24CooltrainerM1DefeatedText

        # 	text_end

        # 

        # LABEL: .YouCouldBecomeATopLeaderText
        # 	text_far _Route24CooltrainerM1YouCouldBecomeATopLeaderText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerM2Text
        # 	text_asm

        self.HL = Route24TrainerHeader0
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route24CooltrainerM3Text
        # 	text_asm

        self.HL = Route24TrainerHeader1
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route24CooltrainerF1Text
        # 	text_asm

        self.HL = Route24TrainerHeader2
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route24Youngster1Text
        # 	text_asm

        self.HL = Route24TrainerHeader3
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route24CooltrainerF2Text
        # 	text_asm

        self.HL = Route24TrainerHeader4
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route24Youngster2Text
        # 	text_asm

        self.HL = Route24TrainerHeader5
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: Route24CooltrainerM2BattleText
        # 	text_far _Route24CooltrainerM2BattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerM2EndBattleText
        # 	text_far _Route24CooltrainerM2EndBattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerM2AfterBattleText
        # 	text_far _Route24CooltrainerM2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerM3BattleText
        # 	text_far _Route24CooltrainerM3BattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerM3EndBattleText
        # 	text_far _Route24CooltrainerM3EndBattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerM3AfterBattleText
        # 	text_far _Route24CooltrainerM3AfterBattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerF1BattleText
        # 	text_far _Route24CooltrainerF1BattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerF1EndBattleText
        # 	text_far _Route24CooltrainerF1EndBattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerF1AfterBattleText
        # 	text_far _Route24CooltrainerF1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route24Youngster1BattleText
        # 	text_far _Route24Youngster1BattleText

        # 	text_end

        # 

        # LABEL: Route24Youngster1EndBattleText
        # 	text_far _Route24Youngster1EndBattleText

        # 	text_end

        # 

        # LABEL: Route24Youngster1AfterBattleText
        # 	text_far _Route24Youngster1AfterBattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerF2BattleText
        # 	text_far _Route24CooltrainerF2BattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerF2EndBattleText
        # 	text_far _Route24CooltrainerF2EndBattleText

        # 	text_end

        # 

        # LABEL: Route24CooltrainerF2AfterBattleText
        # 	text_far _Route24CooltrainerF2AfterBattleText

        # 	text_end

        # 

        # LABEL: Route24Youngster2BattleText
        # 	text_far _Route24Youngster2BattleText

        # 	text_end

        # 

        # LABEL: Route24Youngster2EndBattleText
        # 	text_far _Route24Youngster2EndBattleText

        # 	text_end

        # 

        # LABEL: Route24Youngster2AfterBattleText
        # 	text_far _Route24Youngster2AfterBattleText

        # 	text_end


