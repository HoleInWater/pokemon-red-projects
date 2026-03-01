class Z80_scripts_Daycare:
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
        # LABEL: Daycare_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: Daycare_TextPointers
        # 	def_text_pointers

        # 	dw_const DaycareGentlemanText, TEXT_DAYCARE_GENTLEMAN

        # 

        # LABEL: DaycareGentlemanText
        # 	text_asm

        # self.SaveScreenTilesToBuffer2()
        self.A = [wDayCareInUse]
        self.A = self.A & self.A
        # Jump to nz, .daycareInUse
        self.HL = .IntroText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        self.HL = .ComeAgainText
        # Jump to nz, .done
        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        self.HL = .OnlyHaveOneMonText
        # Jump to z, .done
        self.HL = .WhichMonText
        # self.PrintText()
        self.A = 0
        # 	ld [wUpdateSpritesEnabled], a

        # 	ld [wPartyMenuTypeOrMessageID], a

        # 	ld [wMenuItemToSwap], a

        # self.DisplayPartyMenu()
        # Stack operation: push af
        # self.GBPalWhiteOutWithDelay3()
        # self.RestoreScreenTilesAndReloadTilePatterns()
        # self.LoadGBPal()
        # Stack operation: pop af
        self.HL = .AllRightThenText
        # Jump to c, .done
        # 	callfar KnowsHMMove

        self.HL = .CantAcceptMonWithHMText
        # Jump to c, .done
        self.A = 0
        # 	ld [wPartyAndBillsPCSavedMenuItem], a

        self.A = [wWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        self.HL = .WillLookAfterMonText
        # self.PrintText()
        self.A = 1
        # 	ld [wDayCareInUse], a

        self.A = PARTY_TO_DAYCARE
        # 	ld [wMoveMonType], a

        # self.MoveMon()
        self.A = 0
        # 	ld [wRemoveMonFromBox], a

        # self.RemovePokemon()
        self.A = [wCurPartySpecies]
        # self.PlayCry()
        self.HL = .ComeSeeMeInAWhileText
        # Jump to .done
        # 

        # .daycareInUse

        self.A = 0
        self.HL = wDayCareMonName
        # self.GetPartyMonName()
        self.A = DAYCARE_DATA
        # 	ld [wMonDataLocation], a

        # self.LoadMonData()
        # 	callfar CalcLevelFromExperience

        self.A = self.D
        # Compare A with MAX_LEVEL
        # Jump to c, .skipCalcExp
        # 

        self.D = MAX_LEVEL
        # 	callfar CalcExperience

        self.HL = wDayCareMonExp
        # 	ldh a, [hExperience]

        # 	ld [hli], a

        # 	ldh a, [hExperience + 1]

        # 	ld [hli], a

        # 	ldh a, [hExperience + 2]

        # 	ld [hl], a

        self.D = MAX_LEVEL
        # 

        # .skipCalcExp

        self.A = 0
        # 	ld [wDayCareNumLevelsGrown], a

        self.HL = wDayCareMonBoxLevel
        self.A = [hl]
        # 	ld [wDayCareStartLevel], a

        # Compare A with d
        # 	ld [hl], d

        self.HL = .MonNeedsMoreTimeText
        # Jump to z, .next
        self.A = [wDayCareStartLevel]
        self.B = self.A
        self.A = self.D
        self.A = (self.A - self.B) & 0xFF
        # 	ld [wDayCareNumLevelsGrown], a

        self.HL = .MonHasGrownText
        # 

        # .next

        # self.PrintText()
        self.A = [wPartyCount]
        # Compare A with PARTY_LENGTH
        self.HL = .NoRoomForMonText
        # Jump to z, .leaveMonInDayCare
        self.DE = wDayCareTotalCost
        self.A = 0
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        self.HL = wDayCarePerLevelCost
        self.A = 0x1
        # 	ld [hli], a

        # 	ld [hl], $0

        self.A = [wDayCareNumLevelsGrown]
        self.A = (self.A + 1) & 0xFF
        self.B = self.A
        self.C = 2
        # .calcPriceLoop

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	predef AddBCDPredef

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .calcPriceLoop
        self.HL = .OweMoneyText
        # self.PrintText()
        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        # self.YesNoChoice()
        self.HL = .AllRightThenText
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .leaveMonInDayCare
        self.HL = wDayCareTotalCost
        # 	ldh [hMoney], a

        self.A = [hli]
        # 	ldh [hMoney + 1], a

        self.A = [hl]
        # 	ldh [hMoney + 2], a

        # self.HasEnoughMoney()
        # Jump to nc, .enoughMoney
        self.HL = .NotEnoughMoneyText
        # Jump to .leaveMonInDayCare
        # 

        # .enoughMoney

        self.A = 0
        # 	ld [wDayCareInUse], a

        self.HL = wDayCareNumLevelsGrown
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.DE = wPlayerMoney + 2
        self.C = 0x3
        # 	predef SubBCDPredef

        self.A = SFX_PURCHASE
        # self.PlaySoundWaitForCurrent()
        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.HL = .HeresYourMonText
        # self.PrintText()
        self.A = DAYCARE_TO_PARTY
        # 	ld [wMoveMonType], a

        # self.MoveMon()
        self.A = [wDayCareMonSpecies]
        # 	ld [wCurPartySpecies], a

        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        # Stack operation: push af
        self.BC = wPartyMon2 - wPartyMon1
        # Stack operation: push bc
        self.HL = wPartyMon1Moves
        # self.AddNTimes()
        self.D = self.H
        self.E = self.L
        self.A = 1
        # 	ld [wLearningMovesFromDayCare], a

        # 	predef WriteMonMoves

        # Stack operation: pop bc
        # Stack operation: pop af
        # 

        # ; set mon's HP to max

        self.HL = wPartyMon1HP
        # self.AddNTimes()
        self.D = self.H
        self.E = self.L
        self.BC = wPartyMon1MaxHP - wPartyMon1HP
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        # 

        self.A = [wCurPartySpecies]
        # self.PlayCry()
        self.HL = .GotMonBackText
        # Jump to .done
        # 

        # .leaveMonInDayCare

        self.A = [wDayCareStartLevel]
        # 	ld [wDayCareMonBoxLevel], a

        # 

        # .done

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .IntroText
        # 	text_far _DaycareGentlemanIntroText

        # 	text_end

        # 

        # LABEL: .WhichMonText
        # 	text_far _DaycareGentlemanWhichMonText

        # 	text_end

        # 

        # LABEL: .WillLookAfterMonText
        # 	text_far _DaycareGentlemanWillLookAfterMonText

        # 	text_end

        # 

        # LABEL: .ComeSeeMeInAWhileText
        # 	text_far _DaycareGentlemanComeSeeMeInAWhileText

        # 	text_end

        # 

        # LABEL: .MonHasGrownText
        # 	text_far _DaycareGentlemanMonHasGrownText

        # 	text_end

        # 

        # LABEL: .OweMoneyText
        # 	text_far _DaycareGentlemanOweMoneyText

        # 	text_end

        # 

        # LABEL: .GotMonBackText
        # 	text_far _DaycareGentlemanGotMonBackText

        # 	text_end

        # 

        # LABEL: .MonNeedsMoreTimeText
        # 	text_far _DaycareGentlemanMonNeedsMoreTimeText

        # 	text_end

        # 

        # LABEL: .AllRightThenText
        # 	text_far _DaycareGentlemanAllRightThenText

        # LABEL: .ComeAgainText
        # 	text_far _DaycareGentlemanComeAgainText

        # 	text_end

        # 

        # LABEL: .NoRoomForMonText
        # 	text_far _DaycareGentlemanNoRoomForMonText

        # 	text_end

        # 

        # LABEL: .OnlyHaveOneMonText
        # 	text_far _DaycareGentlemanOnlyHaveOneMonText

        # 	text_end

        # 

        # LABEL: .CantAcceptMonWithHMText
        # 	text_far _DaycareGentlemanCantAcceptMonWithHMText

        # 	text_end

        # 

        # LABEL: .HeresYourMonText
        # 	text_far _DaycareGentlemanHeresYourMonText

        # 	text_end

        # 

        # LABEL: .NotEnoughMoneyText
        # 	text_far _DaycareGentlemanNotEnoughMoneyText

        # 	text_end


