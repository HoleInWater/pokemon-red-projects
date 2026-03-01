class Z80_scripts_Museum1F:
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
        # LABEL: Museum1F_Script
        self.A = 1 << BIT_NO_AUTO_TEXT_BOX
        # 	ld [wAutoTextBoxDrawingControl], a

        self.A = 0
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.HL = Museum1F_ScriptPointers
        self.A = [wMuseum1FCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: Museum1F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const Museum1FDefaultScript, SCRIPT_MUSEUM1F_DEFAULT

        # 	dw_const Museum1FNoopScript,    SCRIPT_MUSEUM1F_NOOP

        # 

        # LABEL: Museum1FDefaultScript
        self.A = [wYCoord]
        # Compare A with 4
        # 	ret nz

        self.A = [wXCoord]
        # Compare A with 9
        # Jump to z, .continue
        self.A = [wXCoord]
        # Compare A with 10
        # 	ret nz

        # .continue

        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = TEXT_MUSEUM1F_SCIENTIST1
        # 	ldh [hTextID], a

        # Jump to DisplayTextID
        # 

        # LABEL: Museum1FNoopScript
        return
        # 

        # LABEL: Museum1F_TextPointers
        # 	def_text_pointers

        # 	dw_const Museum1FScientist1Text, TEXT_MUSEUM1F_SCIENTIST1

        # 	dw_const Museum1FGamblerText,    TEXT_MUSEUM1F_GAMBLER

        # 	dw_const Museum1FScientist2Text, TEXT_MUSEUM1F_SCIENTIST2

        # 	dw_const Museum1FScientist3Text, TEXT_MUSEUM1F_SCIENTIST3

        # 	dw_const Museum1FOldAmberText,   TEXT_MUSEUM1F_OLD_AMBER

        # 

        # LABEL: Museum1FScientist1Text
        # 	text_asm

        self.A = [wYCoord]
        # Compare A with 4
        # Jump to nz, .not_right_of_scientist
        self.A = [wXCoord]
        # Compare A with 13
        # Jump to z, .behind_counter
        # Jump to .check_ticket
        # .not_right_of_scientist

        # Compare A with 3
        # Jump to nz, .not_behind_counter
        self.A = [wXCoord]
        # Compare A with 12
        # Jump to z, .behind_counter
        # .not_behind_counter

        # 	CheckEvent EVENT_BOUGHT_MUSEUM_TICKET

        # Jump to nz, .already_bought_ticket
        self.HL = .GoToOtherSideText
        # self.PrintText()
        # Jump to .done
        # .check_ticket

        # 	CheckEvent EVENT_BOUGHT_MUSEUM_TICKET

        # Jump to z, .no_ticket
        # .already_bought_ticket

        self.HL = .TakePlentyOfTimeText
        # self.PrintText()
        # Jump to .done
        # .no_ticket

        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.HL = .WouldYouLikeToComeInText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .deny_entry
        self.A = 0
        # 	ldh [hMoney], a

        # 	ldh [hMoney + 1], a

        self.A = 0x50
        # 	ldh [hMoney + 2], a

        # self.HasEnoughMoney()
        # Jump to nc, .buy_ticket
        self.HL = .DontHaveEnoughMoneyText
        # self.PrintText()
        # Jump to .deny_entry
        # .buy_ticket

        self.HL = .ThankYouText
        # self.PrintText()
        # 	SetEvent EVENT_BOUGHT_MUSEUM_TICKET

        self.A = 0
        # 	ld [wPriceTemp], a

        # 	ld [wPriceTemp + 1], a

        self.A = 0x50
        # 	ld [wPriceTemp + 2], a

        self.HL = wPriceTemp + 2
        self.DE = wPlayerMoney + 2
        self.C = 0x3
        # 	predef SubBCDPredef

        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.A = SFX_PURCHASE
        # self.PlaySoundWaitForCurrent()
        # self.WaitForSoundToFinish()
        # Jump to .allow_entry
        # .deny_entry

        self.HL = .ComeAgainText
        # self.PrintText()
        self.A = 0x1
        # 	ld [wSimulatedJoypadStatesIndex], a

        self.A = PAD_DOWN
        # 	ld [wSimulatedJoypadStatesEnd], a

        # self.StartSimulatingJoypadStates()
        # self.UpdateSprites()
        # Jump to .done
        # .allow_entry

        self.A = SCRIPT_MUSEUM1F_NOOP
        # 	ld [wMuseum1FCurScript], a

        # Jump to .done
        # 

        # .behind_counter

        self.HL = .DoYouKnowWhatAmberIsText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        # Compare A with $0
        # Jump to nz, .explain_amber
        self.HL = .TheresALabSomewhereText
        # self.PrintText()
        # Jump to .done
        # .explain_amber

        self.HL = .AmberIsFossilizedTreeSapText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .ComeAgainText
        # 	text_far _Museum1FScientist1ComeAgainText

        # 	text_end

        # 

        # LABEL: .WouldYouLikeToComeInText
        # 	text_far _Museum1FScientist1WouldYouLikeToComeInText

        # 	text_end

        # 

        # LABEL: .ThankYouText
        # 	text_far _Museum1FScientist1ThankYouText

        # 	text_end

        # 

        # LABEL: .DontHaveEnoughMoneyText
        # 	text_far _Museum1FScientist1DontHaveEnoughMoneyText

        # 	text_end

        # 

        # LABEL: .DoYouKnowWhatAmberIsText
        # 	text_far _Museum1FScientist1DoYouKnowWhatAmberIsText

        # 	text_end

        # 

        # LABEL: .TheresALabSomewhereText
        # 	text_far _Museum1FScientist1TheresALabSomewhereText

        # 	text_end

        # 

        # LABEL: .AmberIsFossilizedTreeSapText
        # 	text_far _Museum1FScientist1AmberIsFossilizedTreeSapText

        # 	text_end

        # 

        # LABEL: .GoToOtherSideText
        # 	text_far _Museum1FScientist1GoToOtherSideText

        # 	text_end

        # 

        # LABEL: .TakePlentyOfTimeText
        # 	text_far _Museum1FScientist1TakePlentyOfTimeText

        # 	text_end

        # 

        # LABEL: Museum1FGamblerText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _Museum1FGamblerText

        # 	text_end

        # 

        # LABEL: Museum1FScientist2Text
        # 	text_asm

        # 	CheckEvent EVENT_GOT_OLD_AMBER

        # Jump to nz, .got_item
        self.HL = .TakeThisToAPokemonLabText
        # self.PrintText()
        # 	lb bc, OLD_AMBER, 1

        # self.GiveItem()
        # Jump to nc, .bag_full
        # 	SetEvent EVENT_GOT_OLD_AMBER

        self.A = HS_OLD_AMBER
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        self.HL = .ReceivedOldAmberText
        # Jump to .done
        # .bag_full

        self.HL = .YouDontHaveSpaceText
        # Jump to .done
        # .got_item

        self.HL = .GetTheOldAmberCheckText
        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .TakeThisToAPokemonLabText
        # 	text_far _Museum1FScientist2TakeThisToAPokemonLabText

        # 	text_end

        # 

        # LABEL: .ReceivedOldAmberText
        # 	text_far _Museum1FScientist2ReceivedOldAmberText

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: .GetTheOldAmberCheckText
        # 	text_far _Museum1FScientist2GetTheOldAmberCheckText

        # 	text_end

        # 

        # LABEL: .YouDontHaveSpaceText
        # 	text_far _Museum1FScientist2YouDontHaveSpaceText

        # 	text_end

        # 

        # LABEL: Museum1FScientist3Text
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _Museum1FScientist3Text

        # 	text_end

        # 

        # LABEL: Museum1FOldAmberText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _Museum1FOldAmberText

        # 	text_end


