class Z80_scripts_SafariZoneGate:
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
        # LABEL: SafariZoneGate_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = SafariZoneGate_ScriptPointers
        self.A = [wSafariZoneGateCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: SafariZoneGate_ScriptPointers
        # 	def_script_pointers

        # 	dw_const SafariZoneGateDefaultScript,                SCRIPT_SAFARIZONEGATE_DEFAULT

        # 	dw_const SafariZoneGatePlayerMovingRightScript,      SCRIPT_SAFARIZONEGATE_PLAYER_MOVING_RIGHT

        # 	dw_const SafariZoneGateWouldYouLikeToJoinScript,     SCRIPT_SAFARIZONEGATE_WOULD_YOU_LIKE_TO_JOIN

        # 	dw_const SafariZoneGatePlayerMovingUpScript,         SCRIPT_SAFARIZONEGATE_PLAYER_MOVING

        # 	dw_const SafariZoneGatePlayerMovingDownScript,       SCRIPT_SAFARIZONEGATE_PLAYER_MOVING_DOWN

        # 	dw_const SafariZoneGateLeavingSafariScript,          SCRIPT_SAFARIZONEGATE_LEAVING_SAFARI

        # 	dw_const SafariZoneGateSetScriptAfterMoveScript,     SCRIPT_SAFARIZONEGATE_SET_SCRIPT_AFTER_MOVE

        # 	EXPORT SCRIPT_SAFARIZONEGATE_LEAVING_SAFARI ; used by engine/events/hidden_objects/safari_game.asm

        # 

        # LABEL: SafariZoneGateDefaultScript
        self.HL = .PlayerNextToSafariZoneWorker1CoordsArray
        # self.ArePlayerCoordsInArray()
        # 	ret nc

        self.A = TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER1_1
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = SPRITE_FACING_RIGHT
        # 	ld [wSpritePlayerStateData1FacingDirection], a

        self.A = [wCoordIndex]
        # Compare A with 1  #  index of second, lower entry in .PlayerNextToSafariZoneWorker1CoordsArray
        # Jump to z, .player_not_next_to_worker
        self.A = SCRIPT_SAFARIZONEGATE_WOULD_YOU_LIKE_TO_JOIN
        # 	ld [wSafariZoneGateCurScript], a

        return
        # .player_not_next_to_worker

        self.A = PAD_RIGHT
        self.C = 1
        # self.SafariZoneEntranceAutoWalk()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_SAFARIZONEGATE_PLAYER_MOVING_RIGHT
        # 	ld [wSafariZoneGateCurScript], a

        return
        # 

        # LABEL: .PlayerNextToSafariZoneWorker1CoordsArray
        # 	dbmapcoord  3,  2

        # 	dbmapcoord  4,  2

        # 	db -1 ; end

        # 

        # LABEL: SafariZoneGatePlayerMovingRightScript
        # self.SafariZoneGateReturnSimulatedJoypadStateScript()
        # 	ret nz

        # LABEL: SafariZoneGateWouldYouLikeToJoinScript
        self.A = 0
        # 	ldh [hJoyHeld], a

        # 	ld [wJoyIgnore], a

        # self.UpdateSprites()
        self.A = TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER1_WOULD_YOU_LIKE_TO_JOIN
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        return
        # 

        # LABEL: SafariZoneGatePlayerMovingUpScript
        # self.SafariZoneGateReturnSimulatedJoypadStateScript()
        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_SAFARIZONEGATE_LEAVING_SAFARI
        # 	ld [wSafariZoneGateCurScript], a

        return
        # 

        # LABEL: SafariZoneGateLeavingSafariScript
        self.A = PLAYER_DIR_DOWN
        # 	ld [wPlayerMovingDirection], a

        # 	CheckAndResetEvent EVENT_SAFARI_GAME_OVER

        # Jump to z, .leaving_early
        # 	ResetEventReuseHL EVENT_IN_SAFARI_ZONE

        # self.UpdateSprites()
        self.A = PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        self.A = TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER1_GOOD_HAUL_COME_AGAIN
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        self.A = 0
        # 	ld [wNumSafariBalls], a

        self.A = PAD_DOWN
        self.C = 3
        # self.SafariZoneEntranceAutoWalk()
        self.A = SCRIPT_SAFARIZONEGATE_PLAYER_MOVING_DOWN
        # 	ld [wSafariZoneGateCurScript], a

        # Jump to .return
        # .leaving_early

        self.A = TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER1_LEAVING_EARLY
        # 	ldh [hTextID], a

        # self.DisplayTextID()
        # .return

        return
        # 

        # LABEL: SafariZoneGatePlayerMovingDownScript
        # self.SafariZoneGateReturnSimulatedJoypadStateScript()
        # 	ret nz

        self.A = 0
        # 	ld [wJoyIgnore], a

        self.A = SCRIPT_SAFARIZONEGATE_DEFAULT
        # 	ld [wSafariZoneGateCurScript], a

        return
        # 

        # LABEL: SafariZoneGateSetScriptAfterMoveScript
        # self.SafariZoneGateReturnSimulatedJoypadStateScript()
        # 	ret nz

        # self.Delay3()
        self.A = [wNextSafariZoneGateScript]
        # 	ld [wSafariZoneGateCurScript], a

        return
        # 

        # LABEL: SafariZoneEntranceAutoWalk
        # Stack operation: push af
        self.B = 0
        self.A = self.C
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.HL = wSimulatedJoypadStatesEnd
        # Stack operation: pop af
        # self.FillMemory()
        # Jump to StartSimulatingJoypadStates
        # 

        # LABEL: SafariZoneGateReturnSimulatedJoypadStateScript
        self.A = [wSimulatedJoypadStatesIndex]
        self.A = self.A & self.A
        return
        # 

        # LABEL: SafariZoneGate_TextPointers
        # 	def_text_pointers

        # 	dw_const SafariZoneGateSafariZoneWorker1Text,                   TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER1

        # 	dw_const SafariZoneGateSafariZoneWorker2Text,                   TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER2

        # 	dw_const SafariZoneGateSafariZoneWorker1Text,                   TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER1_1

        # 	dw_const SafariZoneGateSafariZoneWorker1WouldYouLikeToJoinText, TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER1_WOULD_YOU_LIKE_TO_JOIN

        # 	dw_const SafariZoneGateSafariZoneWorker1LeavingEarlyText,       TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER1_LEAVING_EARLY

        # 	dw_const SafariZoneGateSafariZoneWorker1GoodHaulComeAgainText,  TEXT_SAFARIZONEGATE_SAFARI_ZONE_WORKER1_GOOD_HAUL_COME_AGAIN

        # 

        # LABEL: SafariZoneGateSafariZoneWorker1Text
        # 	text_far _SafariZoneGateSafariZoneWorker1Text

        # 	text_end

        # 

        # LABEL: SafariZoneGateSafariZoneWorker1WouldYouLikeToJoinText
        # 	text_far _SafariZoneGateSafariZoneWorker1WouldYouLikeToJoinText

        # 	text_asm

        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .PleaseComeAgain
        self.A = 0
        # 	ldh [hMoney], a

        self.A = 0x05
        # 	ldh [hMoney + 1], a

        self.A = 0x00
        # 	ldh [hMoney + 2], a

        # self.HasEnoughMoney()
        # Jump to nc, .success
        self.HL = .NotEnoughMoneyText
        # self.PrintText()
        # Jump to .CantPayWalkDown
        # 

        # .success

        self.A = 0
        # 	ld [wPriceTemp], a

        self.A = 0x05
        # 	ld [wPriceTemp + 1], a

        self.A = 0x00
        # 	ld [wPriceTemp + 2], a

        self.HL = wPriceTemp + 2
        self.DE = wPlayerMoney + 2
        self.C = 3
        # 	predef SubBCDPredef

        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.HL = .MakePaymentText
        # self.PrintText()
        self.A = 30
        # 	ld [wNumSafariBalls], a

        self.A = HIGH(502)
        # 	ld [wSafariSteps], a

        self.A = LOW(502)
        # 	ld [wSafariSteps + 1], a

        self.A = PAD_UP
        self.C = 3
        # self.SafariZoneEntranceAutoWalk()
        # 	SetEvent EVENT_IN_SAFARI_ZONE

        # 	ResetEventReuseHL EVENT_SAFARI_GAME_OVER

        self.A = SCRIPT_SAFARIZONEGATE_PLAYER_MOVING
        # 	ld [wSafariZoneGateCurScript], a

        # Jump to .done
        # 

        # .PleaseComeAgain

        self.HL = .PleaseComeAgainText
        # self.PrintText()
        # .CantPayWalkDown

        self.A = PAD_DOWN
        self.C = 1
        # self.SafariZoneEntranceAutoWalk()
        self.A = SCRIPT_SAFARIZONEGATE_PLAYER_MOVING_DOWN
        # 	ld [wSafariZoneGateCurScript], a

        # .done

        # Jump to TextScriptEnd
        # 

        # .MakePaymentText

        # 	text_far _SafariZoneGateSafariZoneWorker1ThatllBe500PleaseText

        # 	sound_get_item_1

        # 	text_far _SafariZoneGateSafariZoneWorker1CallYouOnThePAText

        # 	text_end

        # 

        # .PleaseComeAgainText

        # 	text_far _SafariZoneGateSafariZoneWorker1PleaseComeAgainText

        # 	text_end

        # 

        # .NotEnoughMoneyText

        # 	text_far _SafariZoneGateSafariZoneWorker1NotEnoughMoneyText

        # 	text_end

        # 

        # LABEL: SafariZoneGateSafariZoneWorker1LeavingEarlyText
        # 	text_far _SafariZoneGateSafariZoneWorker1LeavingEarlyText

        # 	text_asm

        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .not_ready_to_leave
        self.HL = .ReturnSafariBallsText
        # self.PrintText()
        self.A = 0
        # 	ld [wSpritePlayerStateData1FacingDirection], a

        self.A = PAD_DOWN
        self.C = 3
        # self.SafariZoneEntranceAutoWalk()
        # 	ResetEvents EVENT_SAFARI_GAME_OVER, EVENT_IN_SAFARI_ZONE

        self.A = SCRIPT_SAFARIZONEGATE_DEFAULT
        # 	ld [wNextSafariZoneGateScript], a

        # Jump to .set_current_script
        # .not_ready_to_leave

        self.HL = .GoodLuckText
        # self.PrintText()
        self.A = SPRITE_FACING_UP
        # 	ld [wSpritePlayerStateData1FacingDirection], a

        self.A = PAD_UP
        self.C = 1
        # self.SafariZoneEntranceAutoWalk()
        self.A = SCRIPT_SAFARIZONEGATE_LEAVING_SAFARI
        # 	ld [wNextSafariZoneGateScript], a

        # .set_current_script

        self.A = SCRIPT_SAFARIZONEGATE_SET_SCRIPT_AFTER_MOVE
        # 	ld [wSafariZoneGateCurScript], a

        # Jump to TextScriptEnd
        # 

        # .ReturnSafariBallsText

        # 	text_far _SafariZoneGateSafariZoneWorker1ReturnSafariBallsText

        # 	text_end

        # 

        # .GoodLuckText

        # 	text_far _SafariZoneGateSafariZoneWorker1GoodLuckText

        # 	text_end

        # 

        # LABEL: SafariZoneGateSafariZoneWorker1GoodHaulComeAgainText
        # 	text_far _SafariZoneGateSafariZoneWorker1GoodHaulComeAgainText

        # 	text_end

        # 

        # LABEL: SafariZoneGateSafariZoneWorker2Text
        # 	text_asm

        self.HL = .FirstTimeHereText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        self.HL = .YoureARegularHereText
        # Jump to nz, .print_text
        self.HL = .SafariZoneExplanationText
        # .print_text

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # .FirstTimeHereText

        # 	text_far _SafariZoneGateSafariZoneWorker2FirstTimeHereText

        # 	text_end

        # 

        # .SafariZoneExplanationText

        # 	text_far _SafariZoneGateSafariZoneWorker2SafariZoneExplanationText

        # 	text_end

        # 

        # .YoureARegularHereText

        # 	text_far _SafariZoneGateSafariZoneWorker2YoureARegularHereText

        # 	text_end


