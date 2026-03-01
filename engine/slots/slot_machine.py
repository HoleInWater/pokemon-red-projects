class Z80_engine_slots_slot_machine:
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
        # LABEL: PromptUserToPlaySlots
        # self.SaveScreenTilesToBuffer2()
        self.A = BANK(DisplayTextIDInit)
        # 	ASSERT BANK(DisplayTextIDInit) == 1 << BIT_NO_AUTO_TEXT_BOX

        # 	ld [wAutoTextBoxDrawingControl], a ; 1 << BIT_NO_AUTO_TEXT_BOX

        self.B = self.A  #  BANK(DisplayTextIDInit)
        self.HL = DisplayTextIDInit
        # self.Bankswitch()
        self.HL = PlaySlotMachineText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .done  #  if player chose No
        self.A = (self.A - 1) & 0xFF
        # 	ld [wUpdateSpritesEnabled], a

        self.HL = wSlotMachineRerollCounter
        self.A = 0
        # 	ld [hli], a

        # 	ld [hl], SMILE_BUBBLE

        # 	predef EmotionBubble

        # self.GBPalWhiteOutWithDelay3()
        # self.LoadSlotMachineTiles()
        # self.LoadFontTilePatterns()
        self.B = SET_PAL_SLOTS
        # self.RunPaletteCommand()
        # self.GBPalNormal()
        self.A = 0xe4
        # 	ldh [rOBP0], a

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.A = 0
        # 	ld [wSlotMachineAllowMatchesCounter], a

        self.HL = wStoppingWhichSlotMachineWheel
        self.BC = 0x14
        # self.FillMemory()
        # self.MainSlotMachineLoop()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        self.A = 0
        # 	ld [wSlotMachineAllowMatchesCounter], a

        # self.GBPalWhiteOutWithDelay3()
        self.A = 0x1
        # 	ld [wUpdateSpritesEnabled], a

        # self.RunDefaultPaletteCommand()
        # self.ReloadMapSpriteTilePatterns()
        # self.ReloadTilesetTilePatterns()
        # .done

        # self.LoadScreenTilesFromBuffer2()
        # self.Delay3()
        # self.GBPalNormal()
        self.A = [wSlotMachineSavedROMBank]
        # Stack operation: push af
        # Jump to CloseTextDisplay
        # 

        # LABEL: PlaySlotMachineText
        # 	text_far _PlaySlotMachineText

        # 	text_end

        # 

        # LABEL: MainSlotMachineLoop
        # self.SlotMachine_PrintCreditCoins()
        self.A = 0
        self.HL = wPayoutCoins
        # 	ld [hli], a

        # 	ld [hl], a

        # self.SlotMachine_PrintPayoutCoins()
        self.HL = BetHowManySlotMachineText
        # self.PrintText()
        # self.SaveScreenTilesToBuffer1()
        # .loop

        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 2
        # 	ld [wMaxMenuItem], a

        self.A = 12
        # 	ld [wTopMenuItemY], a

        self.A = 15
        # 	ld [wTopMenuItemX], a

        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        # 	ld [wMenuWatchMovingOutOfBounds], a

        # 	hlcoord 14, 11

        self.B = 5
        self.C = 4
        # self.TextBoxBorder()
        # 	hlcoord 16, 12

        self.DE = CoinMultiplierSlotMachineText
        # self.PlaceString()
        # self.HandleMenuInput()
        self.A = self.A & PAD_B
        # Jump to nz, LoadScreenTilesFromBuffer1
        self.A = [wCurrentMenuItem]
        self.B = self.A
        self.A = 3
        self.A = (self.A - self.B) & 0xFF
        # 	ld [wSlotMachineBet], a

        self.HL = wPlayerCoins
        self.C = self.A
        self.A = [hli]
        self.A = self.A & self.A
        # Jump to nz, .skip1
        self.A = [hl]
        # Compare A with c
        # Jump to nc, .skip1
        self.HL = NotEnoughCoinsSlotMachineText
        # self.PrintText()
        # Jump to .loop
        # .skip1

        # self.LoadScreenTilesFromBuffer1()
        # self.SlotMachine_SubtractBetFromPlayerCoins()
        # self.SlotMachine_LightBalls()
        # self.SlotMachine_SetFlags()
        self.A = 4
        self.HL = wSlotMachineWheel1SlipCounter
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # self.WaitForSoundToFinish()
        self.A = SFX_SLOTS_NEW_SPIN
        # self.PlaySound()
        self.HL = StartSlotMachineText
        # self.PrintText()
        # self.SlotMachine_SpinWheels()
        # self.SlotMachine_CheckForMatches()
        self.HL = wPlayerCoins
        self.A = [hli]
        self.A = self.A | [HL]
        # Jump to nz, .skip2
        self.HL = OutOfCoinsSlotMachineText
        # self.PrintText()
        self.C = 60
        # Jump to DelayFrames
        # .skip2

        self.HL = OneMoreGoSlotMachineText
        # self.PrintText()
        # 	hlcoord 14, 12

        # 	lb bc, 13, 15

        self.A = 0  #  YES_NO_MENU
        # 	ld [wTwoOptionMenuID], a

        self.A = TWO_OPTION_MENU
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # 	ret nz

        # self.SlotMachine_PutOutLitBalls()
        # Jump to MainSlotMachineLoop
        # 

        # LABEL: CoinMultiplierSlotMachineText
        # 	db   "×3"

        # 	next "×2"

        # 	next "×1@"

        # 

        # LABEL: OutOfCoinsSlotMachineText
        # 	text_far _OutOfCoinsSlotMachineText

        # 	text_end

        # 

        # LABEL: BetHowManySlotMachineText
        # 	text_far _BetHowManySlotMachineText

        # 	text_end

        # 

        # LABEL: StartSlotMachineText
        # 	text_far _StartSlotMachineText

        # 	text_end

        # 

        # LABEL: NotEnoughCoinsSlotMachineText
        # 	text_far _NotEnoughCoinsSlotMachineText

        # 	text_end

        # 

        # LABEL: OneMoreGoSlotMachineText
        # 	text_far _OneMoreGoSlotMachineText

        # 	text_end

        # 

        # LABEL: SlotMachine_SetFlags
        self.HL = wSlotMachineFlags
        # 	bit BIT_SLOTS_CAN_WIN_WITH_7_OR_BAR, [hl]

        # 	ret nz

        self.A = [wSlotMachineAllowMatchesCounter]
        self.A = self.A & self.A
        # Jump to nz, .allowMatches
        # self.Random()
        self.A = self.A & self.A
        # Jump to z, .setAllowMatchesCounter  #  1/256 (~0.4%) chance
        self.B = self.A
        self.A = [wSlotMachineSevenAndBarModeChance]
        # Compare A with b
        # Jump to c, .allowSevenAndBarMatches
        self.A = 210
        # Compare A with b
        # Jump to c, .allowMatches  #  55/256 (~21.5%) chance
        # 	ld [hl], 0

        return
        # .allowMatches

        # 	set BIT_SLOTS_CAN_WIN, [hl]

        return
        # .setAllowMatchesCounter

        self.A = 60
        # 	ld [wSlotMachineAllowMatchesCounter], a

        return
        # .allowSevenAndBarMatches

        # 	set BIT_SLOTS_CAN_WIN_WITH_7_OR_BAR, [hl]

        return
        # 

        # LABEL: SlotMachine_SpinWheels
        self.C = 20
        # .loop1

        # Stack operation: push bc
        # self.SlotMachine_AnimWheel1()
        # self.SlotMachine_AnimWheel2()
        # self.SlotMachine_AnimWheel3()
        self.C = 2
        # self.DelayFrames()
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop1
        self.A = 0
        # 	ld [wStoppingWhichSlotMachineWheel], a

        # .loop2

        # self.SlotMachine_HandleInputWhileWheelsSpin()
        # self.SlotMachine_StopOrAnimWheel1()
        # self.SlotMachine_StopOrAnimWheel2()
        # self.SlotMachine_StopOrAnimWheel3()
        # 	ret c

        self.A = [wOnSGB]
        # 	xor $1

        self.A = (self.A + 1) & 0xFF
        self.C = self.A
        # self.DelayFrames()
        # Jump to .loop2
        # 

        # ; Note that the wheels can only stop when a symbol is centred in the wheel

        # ; and thus 3 full symbols rather than 2 full symbols and 2 half symbols are

        # ; visible. The 3 functions below ensure this by checking if the wheel offset

        # ; is even before stopping the wheel.

        # 

        # LABEL: SlotMachine_StopOrAnimWheel1
        self.A = [wStoppingWhichSlotMachineWheel]
        # Compare A with 1
        # Jump to c, .animWheel
        self.DE = wSlotMachineWheel1Offset
        self.A = [de]
        # 	rra

        # Jump to nc, .animWheel  #  check that a symbol is centred in the wheel
        self.HL = wSlotMachineWheel1SlipCounter
        self.A = [hl]
        self.A = self.A & self.A
        # 	ret z

        # 	dec [hl]

        # self.SlotMachine_StopWheel1Early()
        # 	ret nz

        # .animWheel

        # Jump to SlotMachine_AnimWheel1
        # 

        # LABEL: SlotMachine_StopOrAnimWheel2
        self.A = [wStoppingWhichSlotMachineWheel]
        # Compare A with 2
        # Jump to c, .animWheel
        self.DE = wSlotMachineWheel2Offset
        self.A = [de]
        # 	rra

        # Jump to nc, .animWheel  #  check that a symbol is centred in the wheel
        self.HL = wSlotMachineWheel2SlipCounter
        self.A = [hl]
        self.A = self.A & self.A
        # 	ret z

        # 	dec [hl]

        # self.SlotMachine_StopWheel2Early()
        # 	ret z

        # .animWheel

        # Jump to SlotMachine_AnimWheel2
        # 

        # LABEL: SlotMachine_StopOrAnimWheel3
        self.A = [wStoppingWhichSlotMachineWheel]
        # Compare A with 3
        # Jump to c, .animWheel
        self.DE = wSlotMachineWheel3Offset
        self.A = [de]
        # 	rra

        # Jump to nc, .animWheel  #  check that a symbol is centred in the wheel
        # ; wheel 3 stops as soon as possible

        # 	scf

        return
        # .animWheel

        # self.SlotMachine_AnimWheel3()
        self.A = self.A & self.A
        return
        # 

        # LABEL: SlotMachine_StopWheel1Early
        # self.SlotMachine_GetWheel1Tiles()
        self.HL = wSlotMachineWheel1BottomTile
        self.A = [wSlotMachineFlags]
        self.A = self.A & 1 << BIT_SLOTS_CAN_WIN_WITH_7_OR_BAR
        # Jump to nz, .sevenAndBarMode
        # ; Stop early if the middle symbol is not a cherry.

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with HIGH(SLOTSCHERRY)
        # Jump to nz, .stopWheel
        return
        # ; Bug: This looks intended to make the wheel stop when a

        # ; 7 symbol was visible, but instead the wheel stops randomly.

        # .sevenAndBarMode

        self.C = 0x3
        # .loop

        self.A = [hli]
        # Compare A with HIGH(SLOTS7)
        # Jump to c, .stopWheel  #  condition never true
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # .stopWheel

        self.A = (self.A + 1) & 0xFF
        self.HL = wSlotMachineWheel1SlipCounter
        # 	ld [hl], 0

        return
        # 

        # LABEL: SlotMachine_StopWheel2Early
        # self.SlotMachine_GetWheel2Tiles()
        self.A = [wSlotMachineFlags]
        self.A = self.A & 1 << BIT_SLOTS_CAN_WIN_WITH_7_OR_BAR
        # Jump to nz, .sevenAndBarMode
        # ; Stop early if any symbols are lined up in the first two wheels.

        # self.SlotMachine_FindWheel1Wheel2Matches()
        # 	ret nz

        # Jump to .stopWheel
        # ; Stop early if two 7 symbols or two bar symbols are lined up in the first two

        # ; wheels OR if no symbols are lined up and the bottom symbol in wheel 2 is a

        # ; 7 symbol or bar symbol. The second part could be a bug or a way to reduce the

        # ; player's odds.

        # .sevenAndBarMode

        # self.SlotMachine_FindWheel1Wheel2Matches()
        self.A = [de]
        # Compare A with HIGH(SLOTSBAR) + 1
        # 	ret nc

        # .stopWheel

        self.A = 0
        # 	ld [wSlotMachineWheel2SlipCounter], a

        return
        # 

        # LABEL: SlotMachine_FindWheel1Wheel2Matches
        # ; return whether wheel 1 and wheel 2's current positions allow a match (given

        # ; that wheel 3 stops in a good position) in Z

        self.HL = wSlotMachineWheel1BottomTile
        self.DE = wSlotMachineWheel2BottomTile
        self.A = [de]
        # Compare A with [hl]  #  wheel 1 bottom, wheel 2 bottom
        # 	ret z

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # Compare A with [hl]  #  wheel 1 bottom, wheel 2 middle
        # 	ret z

        self.HL = (self.HL + 1) & 0xFF
        # Compare A with [hl]  #  wheel 1 middle, wheel 2 middle
        # 	ret z

        self.HL = (self.HL + 1) & 0xFF
        # Compare A with [hl]  #  wheel 1 top, wheel 2 middle
        # 	ret z

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # Compare A with [hl]  #  wheel 1 top, wheel 2 top
        # 	ret z

        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        return
        # 

        # LABEL: SlotMachine_CheckForMatches
        # self.SlotMachine_GetWheel3Tiles()
        self.A = [wSlotMachineBet]
        # Compare A with 2
        # Jump to z, .checkMatchesFor2CoinBet
        # Compare A with 1
        # Jump to z, .checkMatchFor1CoinBet
        # ; 3 coin bet allows diagonal matches (plus the matches for 1/2 coin bets)

        self.HL = wSlotMachineWheel1BottomTile
        self.DE = wSlotMachineWheel2MiddleTile
        self.BC = wSlotMachineWheel3TopTile
        # self.SlotMachine_CheckForMatch()
        # Jump to z, .foundMatch
        self.HL = wSlotMachineWheel1TopTile
        self.DE = wSlotMachineWheel2MiddleTile
        self.BC = wSlotMachineWheel3BottomTile
        # self.SlotMachine_CheckForMatch()
        # Jump to z, .foundMatch
        # ; 2 coin bet allows top/bottom horizontal matches (plus the match for a 1 coin bet)

        # .checkMatchesFor2CoinBet

        self.HL = wSlotMachineWheel1TopTile
        self.DE = wSlotMachineWheel2TopTile
        self.BC = wSlotMachineWheel3TopTile
        # self.SlotMachine_CheckForMatch()
        # Jump to z, .foundMatch
        self.HL = wSlotMachineWheel1BottomTile
        self.DE = wSlotMachineWheel2BottomTile
        self.BC = wSlotMachineWheel3BottomTile
        # self.SlotMachine_CheckForMatch()
        # Jump to z, .foundMatch
        # ; 1 coin bet only allows a middle horizontal match

        # .checkMatchFor1CoinBet

        self.HL = wSlotMachineWheel1MiddleTile
        self.DE = wSlotMachineWheel2MiddleTile
        self.BC = wSlotMachineWheel3MiddleTile
        # self.SlotMachine_CheckForMatch()
        # Jump to z, .foundMatch
        self.A = [wSlotMachineFlags]
        self.A = self.A & (1 << BIT_SLOTS_CAN_WIN) | (1 << BIT_SLOTS_CAN_WIN_WITH_7_OR_BAR)
        # Jump to z, .noMatch
        self.HL = wSlotMachineRerollCounter
        # 	dec [hl]

        # Jump to nz, .rollWheel3DownByOneSymbol
        # .noMatch

        self.HL = NotThisTimeText
        # self.PrintText()
        # .done

        self.A = 0
        # 	ld [wMuteAudioAndPauseMusic], a

        return
        # .rollWheel3DownByOneSymbol

        # self.SlotMachine_AnimWheel3()
        # self.DelayFrame()
        # self.SlotMachine_AnimWheel3()
        # self.DelayFrame()
        # Jump to SlotMachine_CheckForMatches
        # .foundMatch

        self.A = [wSlotMachineFlags]
        self.A = self.A & (1 << BIT_SLOTS_CAN_WIN) | (1 << BIT_SLOTS_CAN_WIN_WITH_7_OR_BAR)
        # Jump to z, .rollWheel3DownByOneSymbol  #  roll wheel if player isn't allowed to win
        self.A = self.A & 1 << BIT_SLOTS_CAN_WIN_WITH_7_OR_BAR
        # Jump to nz, .acceptMatch
        # ; if 7/bar matches aren't enabled and the match was a 7/bar symbol, roll wheel

        self.A = [hl]
        # Compare A with HIGH(SLOTSBAR) + 1
        # Jump to c, .rollWheel3DownByOneSymbol
        # .acceptMatch

        self.A = [hl]
        self.A = (self.A - $2) & 0xFF
        # 	ld [wSlotMachineWinningSymbol], a

        self.HL = SlotRewardPointers
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.E = self.A
        self.A = [hli]
        self.D = self.A
        # Stack operation: push de
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = wStringBuffer
        self.BC = 4
        # self.CopyData()
        # Stack operation: pop hl
        self.DE = .flashScreenLoop
        # Stack operation: push de
        # Jump to hl
        # 

        # .flashScreenLoop

        # 	ldh a, [rBGP]

        # 	xor $40

        # 	ldh [rBGP], a

        self.C = 5
        # self.DelayFrames()
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .flashScreenLoop
        self.HL = wPayoutCoins
        # 	ld [hl], d

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], e

        # self.SlotMachine_PrintPayoutCoins()
        self.HL = SymbolLinedUpSlotMachineText
        # self.PrintText()
        # self.WaitForTextScrollButtonPress()
        # self.SlotMachine_PayCoinsToPlayer()
        # self.SlotMachine_PrintPayoutCoins()
        self.A = 0xe4
        # 	ldh [rOBP0], a

        # Jump to .done
        # 

        # LABEL: SymbolLinedUpSlotMachineText
        # 	text_asm

        # Stack operation: push bc
        # self.SlotMachine_PrintWinningSymbol()
        self.HL = LinedUpText
        # Stack operation: pop bc
        self.BC = (self.BC + 1) & 0xFF
        self.BC = (self.BC + 1) & 0xFF
        self.BC = (self.BC + 1) & 0xFF
        self.BC = (self.BC + 1) & 0xFF
        return
        # 

        # LABEL: LinedUpText
        # 	text_far _LinedUpText

        # 	text_end

        # 

        # LABEL: SlotRewardPointers
        # 	dw SlotReward300Func

        # 	dw SlotReward300Text

        # 	dw SlotReward100Func

        # 	dw SlotReward100Text

        # 	dw SlotReward8Func

        # 	dw SlotReward8Text

        # 	dw SlotReward15Func

        # 	dw SlotReward15Text

        # 	dw SlotReward15Func

        # 	dw SlotReward15Text

        # 	dw SlotReward15Func

        # 	dw SlotReward15Text

        # 

        # LABEL: SlotReward300Text
        # 	db "300@"

        # 

        # LABEL: SlotReward100Text
        # 	db "100@"

        # 

        # LABEL: SlotReward8Text
        # 	db "8@"

        # 

        # LABEL: SlotReward15Text
        # 	db "15@"

        # 

        # LABEL: NotThisTimeText
        # 	text_far _NotThisTimeText

        # 	text_end

        # 

        # ; compares the slot machine tiles at bc, de, and hl

        # LABEL: SlotMachine_CheckForMatch
        self.A = [de]
        # Compare A with [hl]
        # 	ret nz

        self.A = [bc]
        # Compare A with [hl]
        return
        # 

        # LABEL: SlotMachine_GetWheel3Tiles
        self.DE = wSlotMachineWheel3BottomTile
        self.HL = SlotMachineWheel3
        self.A = [wSlotMachineWheel3Offset]
        # self.SlotMachine_GetWheelTiles()
        # 

        # LABEL: SlotMachine_GetWheel2Tiles
        self.DE = wSlotMachineWheel2BottomTile
        self.HL = SlotMachineWheel2
        self.A = [wSlotMachineWheel2Offset]
        # self.SlotMachine_GetWheelTiles()
        # 

        # LABEL: SlotMachine_GetWheel1Tiles
        self.DE = wSlotMachineWheel1BottomTile
        self.HL = SlotMachineWheel1
        self.A = [wSlotMachineWheel1Offset]
        # 

        # LABEL: SlotMachine_GetWheelTiles
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.C = 3
        # .loop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: SlotReward8Func
        self.HL = wSlotMachineAllowMatchesCounter
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .skip
        # 	dec [hl]

        # .skip

        self.B = 0x2
        self.DE = 8
        return
        # 

        # LABEL: SlotReward15Func
        self.HL = wSlotMachineAllowMatchesCounter
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .skip
        # 	dec [hl]

        # .skip

        self.B = 0x4
        self.DE = 15
        return
        # 

        # LABEL: SlotReward100Func
        self.A = SFX_GET_KEY_ITEM
        # self.PlaySound()
        self.A = 0
        # 	ld [wSlotMachineFlags], a

        self.B = 0x8
        self.DE = 100
        return
        # 

        # LABEL: SlotReward300Func
        self.HL = YeahText
        # self.PrintText()
        self.A = SFX_GET_ITEM_2
        # self.PlaySound()
        # self.Random()
        # Compare A with $80
        self.A = 0
        # Jump to c, .skip
        # 	ld [wSlotMachineFlags], a

        # .skip

        # 	ld [wSlotMachineAllowMatchesCounter], a

        self.B = 0x14
        self.DE = 300
        return
        # 

        # LABEL: YeahText
        # 	text_far _YeahText

        # 	text_pause

        # 	text_end

        # 

        # LABEL: SlotMachine_PrintWinningSymbol
        # ; prints winning symbol and down arrow in text box

        # 	hlcoord 2, 14

        self.A = [wSlotMachineWinningSymbol]
        # 	add $25

        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [hld], a

        self.A = (self.A + 1) & 0xFF
        self.DE = 0x-SCREEN_WIDT
        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a

        # 	hlcoord 18, 16

        # 	ld [hl], "▼"

        return
        # 

        # LABEL: SlotMachine_SubtractBetFromPlayerCoins
        self.HL = wTempCoins2 + 1
        self.A = [wSlotMachineBet]
        # 	ld [hld], a

        self.A = 0
        # 	ld [hli], a

        self.DE = wPlayerCoins + 1
        self.C = 0x2
        # 	predef SubBCDPredef

        # 

        # LABEL: SlotMachine_PrintCreditCoins
        # 	hlcoord 5, 1

        self.DE = wPlayerCoins
        self.C = 2
        # Jump to PrintBCDNumber
        # 

        # LABEL: SlotMachine_PrintPayoutCoins
        # 	hlcoord 11, 1

        self.DE = wPayoutCoins
        # 	lb bc, LEADING_ZEROES | 2, 4 ; 2 bytes, 4 digits

        # Jump to PrintNumber
        # 

        # LABEL: SlotMachine_PayCoinsToPlayer
        self.A = TRUE
        # 	ld [wMuteAudioAndPauseMusic], a

        # self.WaitForSoundToFinish()
        # 

        # ; Put 1 in the temp coins variable. This value is added to the player's coins

        # ; repeatedly so the player can watch the value go up 1 coin at a time.

        self.HL = wTempCoins1
        self.A = 0
        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a

        # 

        self.A = 5
        # 	ld [wAnimCounter], a

        # 

        # ; Subtract 1 from the payout amount and add 1 to the player's coins each

        # ; iteration until the payout amount reaches 0.

        # .loop

        self.A = [wPayoutCoins + 1]
        self.L = self.A
        self.A = [wPayoutCoins]
        self.H = self.A
        self.A = self.A | self.L
        # 	ret z

        self.DE = -1
        self.HL = (self.HL + DE) & 0xFF
        self.A = self.L
        # 	ld [wPayoutCoins + 1], a

        self.A = self.H
        # 	ld [wPayoutCoins], a

        self.HL = wTempCoins1 + 1
        self.DE = wPlayerCoins + 1
        self.C = 0x2
        # 	predef AddBCDPredef

        # self.SlotMachine_PrintCreditCoins()
        # self.SlotMachine_PrintPayoutCoins()
        self.A = SFX_SLOTS_REWARD
        # self.PlaySound()
        self.A = [wAnimCounter]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .skip1
        # 	ldh a, [rOBP0]

        # 	xor $40 ; make the slot wheel symbols flash

        # 	ldh [rOBP0], a

        self.A = 5
        # .skip1

        # 	ld [wAnimCounter], a

        self.A = [wSlotMachineWinningSymbol]
        # Compare A with HIGH(SLOTSBAR) + 1
        self.C = 8
        # Jump to nc, .skip2
        # 	srl c ; c = 4 (make the the coins transfer faster if the symbol was 7 or bar)

        # .skip2

        # self.DelayFrames()
        # Jump to .loop
        # 

        # LABEL: SlotMachine_PutOutLitBalls
        self.A = 0x23
        # 	ld [wNewSlotMachineBallTile], a

        # Jump to SlotMachine_UpdateThreeCoinBallTiles
        # 

        # LABEL: SlotMachine_LightBalls
        self.A = 0x14
        # 	ld [wNewSlotMachineBallTile], a

        self.A = [wSlotMachineBet]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, SlotMachine_UpdateOneCoinBallTiles
        self.A = (self.A - 1) & 0xFF
        # Jump to z, SlotMachine_UpdateTwoCoinBallTiles
        # 

        # LABEL: SlotMachine_UpdateThreeCoinBallTiles
        # 	hlcoord 3, 2

        # self.SlotMachine_UpdateBallTiles()
        # 	hlcoord 3, 10

        # self.SlotMachine_UpdateBallTiles()
        # 

        # LABEL: SlotMachine_UpdateTwoCoinBallTiles
        # 	hlcoord 3, 4

        # self.SlotMachine_UpdateBallTiles()
        # 	hlcoord 3, 8

        # self.SlotMachine_UpdateBallTiles()
        # 

        # LABEL: SlotMachine_UpdateOneCoinBallTiles
        # 	hlcoord 3, 6

        # 

        # LABEL: SlotMachine_UpdateBallTiles
        self.A = [wNewSlotMachineBallTile]
        # 	ld [hl], a

        self.BC = 13
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a

        self.BC = 7
        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a

        self.BC = 13
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hl], a

        return
        # 

        # LABEL: SlotMachine_AnimWheel1
        self.BC = SlotMachineWheel1
        self.DE = wSlotMachineWheel1Offset
        self.HL = wShadowOAMSprite00
        self.A = 0x30
        # 	ld [wBaseCoordX], a

        # Jump to SlotMachine_AnimWheel
        # 

        # LABEL: SlotMachine_AnimWheel2
        self.BC = SlotMachineWheel2
        self.DE = wSlotMachineWheel2Offset
        self.HL = wShadowOAMSprite12
        self.A = 0x50
        # 	ld [wBaseCoordX], a

        # Jump to SlotMachine_AnimWheel
        # 

        # LABEL: SlotMachine_AnimWheel3
        self.BC = SlotMachineWheel3
        self.DE = wSlotMachineWheel3Offset
        self.HL = wShadowOAMSprite24
        self.A = 0x70
        # 	ld [wBaseCoordX], a

        # 

        # LABEL: SlotMachine_AnimWheel
        self.A = 0x58
        # 	ld [wBaseCoordY], a

        # Stack operation: push de
        self.A = [de]
        self.D = self.B
        # 	add c

        self.E = self.A
        # Jump to nc, .loop
        self.D = (self.D + 1) & 0xFF
        # .loop

        self.A = [wBaseCoordY]
        # 	ld [hli], a

        self.A = [wBaseCoordX]
        # 	ld [hli], a

        self.A = [de]
        # 	ld [hli], a

        self.A = 0x80
        # 	ld [hli], a

        self.A = [wBaseCoordY]
        # 	ld [hli], a

        self.A = [wBaseCoordX]
        # 	add $8

        # 	ld [hli], a

        self.A = [de]
        self.A = (self.A + 1) & 0xFF
        # 	ld [hli], a

        self.A = 0x80
        # 	ld [hli], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [wBaseCoordY]
        self.A = (self.A - $8) & 0xFF
        # 	ld [wBaseCoordY], a

        # Compare A with $28
        # Jump to nz, .loop
        # Stack operation: pop de
        self.A = [de]
        self.A = (self.A + 1) & 0xFF  #  advance the offset so that the wheel animates
        # Compare A with 30
        # Jump to nz, .skip
        self.A = 0  #  wrap around to 0 when the offset reaches 30
        # .skip

        # 	ld [de], a

        return
        # 

        # LABEL: SlotMachine_HandleInputWhileWheelsSpin
        # self.DelayFrame()
        # self.JoypadLowSensitivity()
        # 	ldh a, [hJoy5]

        self.A = self.A & PAD_A
        # 	ret z

        self.HL = wStoppingWhichSlotMachineWheel
        self.A = [hl]
        self.A = (self.A - 1) & 0xFF
        self.DE = wSlotMachineWheel1SlipCounter
        # Jump to z, .skip
        self.A = (self.A - 1) & 0xFF
        self.DE = wSlotMachineWheel2SlipCounter
        # Jump to z, .skip
        # .loop

        # 	inc [hl]

        self.A = SFX_SLOTS_STOP_WHEEL
        # Jump to PlaySound
        # .skip

        self.A = [de]
        self.A = self.A & self.A
        # 	ret nz

        # Jump to .loop
        # 

        # LABEL: LoadSlotMachineTiles
        # self.DisableLCD()
        self.HL = SlotMachineTiles2
        self.DE = vChars0
        self.BC = 0x1c tiles  #  should be SlotMachineTiles2End - SlotMachineTiles2, or $18 tiles
        self.A = BANK(SlotMachineTiles2)
        # self.FarCopyData2()
        self.HL = SlotMachineTiles1
        self.DE = vChars2
        self.BC = SlotMachineTiles1End - SlotMachineTiles1
        self.A = BANK(SlotMachineTiles1)
        # self.FarCopyData2()
        self.HL = SlotMachineTiles2
        self.DE = vChars2 tile $25
        self.BC = 0x1c tiles  #  should be SlotMachineTiles2End - SlotMachineTiles2, or $18 tiles
        self.A = BANK(SlotMachineTiles2)
        # self.FarCopyData2()
        self.HL = SlotMachineMap
        # 	decoord 0, 0

        self.BC = SlotMachineMapEnd - SlotMachineMap
        # self.CopyData()
        # self.EnableLCD()
        self.HL = wSlotMachineWheel1Offset
        self.A = 0x1c
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # self.SlotMachine_AnimWheel1()
        # self.SlotMachine_AnimWheel2()
        # Jump to SlotMachine_AnimWheel3
        # 

        # LABEL: SlotMachineMap
        # 	INCBIN "gfx/slots/slots.tilemap"

        # LABEL: SlotMachineMapEnd
        # 

        # INCLUDE "data/events/slot_machine_wheels.asm"

        # 

        # LABEL: SlotMachineTiles1
        # IF DEF(_RED)

        # 	INCBIN "gfx/slots/red_slots_1.2bpp"

        # ENDC

        # IF DEF(_BLUE)

        # 	INCBIN "gfx/slots/blue_slots_1.2bpp"

        # ENDC

        # LABEL: SlotMachineTiles1End

