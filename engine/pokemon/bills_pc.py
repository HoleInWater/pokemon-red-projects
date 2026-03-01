class Z80_engine_pokemon_bills_pc:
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
        # LABEL: DisplayPCMainMenu:
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # self.SaveScreenTilesToBuffer2()
        self.A = [wNumHoFTeams]
        self.A = self.A & self.A
        # Jump to nz, .leaguePCAvailable
        # 	CheckEvent EVENT_GOT_POKEDEX

        # Jump to z, .noOaksPC
        self.A = [wNumHoFTeams]
        self.A = self.A & self.A
        # Jump to nz, .leaguePCAvailable
        # 	hlcoord 0, 0

        self.B = 8
        self.C = 14
        # Jump to .next
        # .noOaksPC

        # 	hlcoord 0, 0

        self.B = 6
        self.C = 14
        # Jump to .next
        # .leaguePCAvailable

        # 	hlcoord 0, 0

        self.B = 10
        self.C = 14
        # .next

        # self.TextBoxBorder()
        # self.UpdateSprites()
        self.A = 3
        # 	ld [wMaxMenuItem], a

        # 	CheckEvent EVENT_MET_BILL

        # Jump to nz, .metBill
        # 	hlcoord 2, 2

        self.DE = SomeonesPCText
        # Jump to .next2
        # .metBill

        # 	hlcoord 2, 2

        self.DE = BillsPCText
        # .next2

        # self.PlaceString()
        # 	hlcoord 2, 4

        self.DE = wPlayerName
        # self.PlaceString()
        self.L = self.C
        self.H = self.B
        self.DE = PlayersPCText
        # self.PlaceString()
        # 	CheckEvent EVENT_GOT_POKEDEX

        # Jump to z, .noOaksPC2
        # 	hlcoord 2, 6

        self.DE = OaksPCText
        # self.PlaceString()
        self.A = [wNumHoFTeams]
        self.A = self.A & self.A
        # Jump to z, .noLeaguePC
        self.A = 4
        # 	ld [wMaxMenuItem], a

        # 	hlcoord 2, 8

        self.DE = PKMNLeaguePCText
        # self.PlaceString()
        # 	hlcoord 2, 10

        self.DE = LogOffPCText
        # Jump to .next3
        # .noLeaguePC

        # 	hlcoord 2, 8

        self.DE = LogOffPCText
        # Jump to .next3
        # .noOaksPC2

        self.A = 0x2
        # 	ld [wMaxMenuItem], a

        # 	hlcoord 2, 6

        self.DE = LogOffPCText
        # .next3

        # self.PlaceString()
        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 2
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        return
        # 

        # SomeonesPCText:   db "SOMEONE's PC@"

        # BillsPCText:      db "BILL's PC@"

        # PlayersPCText:    db "'s PC@"

        # OaksPCText:       db "PROF.OAK's PC@"

        # PKMNLeaguePCText: db "<PKMN>LEAGUE@"

        # LogOffPCText:     db "LOG OFF@"

        # 

        # LABEL: BillsPC_:
        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.A = 0
        # 	ld [wParentMenuItem], a

        self.A = (self.A + 1) & 0xFF  #  MONSTER_NAME
        # 	ld [wNameListType], a

        # self.LoadHpBarAndStatusTilePatterns()
        self.A = [wListScrollOffset]
        # Stack operation: push af
        self.A = [wMiscFlags]
        # 	bit BIT_USING_GENERIC_PC, a

        # Jump to nz, BillsPCMenu
        # ; accessing it directly

        self.A = SFX_TURN_ON_PC
        # self.PlaySound()
        self.HL = SwitchOnText
        # self.PrintText()
        # 

        # LABEL: BillsPCMenu
        self.A = [wParentMenuItem]
        # 	ld [wCurrentMenuItem], a

        self.HL = vChars2 tile $78
        self.DE = PokeballTileGraphics
        # 	lb bc, BANK(PokeballTileGraphics), 1

        # self.CopyVideoData()
        # self.LoadScreenTilesFromBuffer2DisableBGTransfer()
        # 	hlcoord 0, 0

        self.B = 10
        self.C = 12
        # self.TextBoxBorder()
        # 	hlcoord 2, 2

        self.DE = BillsPCMenuText
        # self.PlaceString()
        self.HL = wTopMenuItemY
        self.A = 2
        # 	ld [hli], a ; wTopMenuItemY

        self.A = (self.A - 1) & 0xFF
        # 	ld [hli], a ; wTopMenuItemX

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = 4
        # 	ld [hli], a ; wMaxMenuItem

        self.A = PAD_A | PAD_B
        # 	ld [hli], a ; wMenuWatchedKeys

        self.A = 0
        # 	ld [hli], a ; wLastMenuItem

        # 	ld [hli], a ; wPartyAndBillsPCSavedMenuItem

        self.HL = wListScrollOffset
        # 	ld [hli], a ; wListScrollOffset

        # 	ld [hl], a ; wMenuWatchMovingOutOfBounds

        # 	ld [wPlayerMonNumber], a

        self.HL = WhatText
        # self.PrintText()
        # 	hlcoord 9, 14

        self.B = 2
        self.C = 9
        # self.TextBoxBorder()
        self.A = [wCurrentBoxNum]
        self.A = self.A & BOX_NUM_MASK
        # Compare A with 9
        # Jump to c, .singleDigitBoxNum
        # ; two digit box num

        self.A = (self.A - 9) & 0xFF
        # 	hlcoord 17, 16

        # 	ld [hl], "1"

        # 	add "0"

        # Jump to .next
        # .singleDigitBoxNum

        # 	add "1"

        # .next

        # 	ldcoord_a 18, 16

        # 	hlcoord 10, 16

        self.DE = BoxNoPCText
        # self.PlaceString()
        self.A = 1
        # 	ldh [hAutoBGTransferEnabled], a

        # self.Delay3()
        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, ExitBillsPC
        # self.PlaceUnfilledArrowMenuCursor()
        self.A = [wCurrentMenuItem]
        # 	ld [wParentMenuItem], a

        self.A = self.A & self.A
        # Jump to z, BillsPCWithdraw  #  withdraw
        # Compare A with $1
        # Jump to z, BillsPCDeposit  #  deposit
        # Compare A with $2
        # Jump to z, BillsPCRelease  #  release
        # Compare A with $3
        # Jump to z, BillsPCChangeBox  #  change box
        # 

        # LABEL: ExitBillsPC
        self.A = [wMiscFlags]
        # 	bit BIT_USING_GENERIC_PC, a

        # Jump to nz, .next
        # ; accessing it directly

        # self.LoadTextBoxTilePatterns()
        self.A = SFX_TURN_OFF_PC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # .next

        self.HL = wMiscFlags
        # 	res BIT_NO_MENU_BUTTON_SOUND, [hl]

        # self.LoadScreenTilesFromBuffer2()
        # Stack operation: pop af
        # 	ld [wListScrollOffset], a

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        return
        # 

        # LABEL: BillsPCDeposit
        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .partyLargeEnough
        self.HL = CantDepositLastMonText
        # self.PrintText()
        # Jump to BillsPCMenu
        # .partyLargeEnough

        self.A = [wBoxCount]
        # Compare A with MONS_PER_BOX
        # Jump to nz, .boxNotFull
        self.HL = BoxFullText
        # self.PrintText()
        # Jump to BillsPCMenu
        # .boxNotFull

        self.HL = wPartyCount
        # self.DisplayMonListMenu()
        # Jump to c, BillsPCMenu
        # self.DisplayDepositWithdrawMenu()
        # Jump to nc, BillsPCMenu
        self.A = [wCurPartySpecies]
        # self.GetCryData()
        # self.PlaySoundWaitForCurrent()
        self.A = PARTY_TO_BOX
        # 	ld [wMoveMonType], a

        # self.MoveMon()
        self.A = 0
        # 	ld [wRemoveMonFromBox], a

        # self.RemovePokemon()
        # self.WaitForSoundToFinish()
        self.HL = wBoxNumString
        self.A = [wCurrentBoxNum]
        self.A = self.A & BOX_NUM_MASK
        # Compare A with 9
        # Jump to c, .singleDigitBoxNum
        self.A = (self.A - 9) & 0xFF
        # 	ld [hl], "1"

        self.HL = (self.HL + 1) & 0xFF
        # 	add "0"

        # Jump to .next
        # .singleDigitBoxNum

        # 	add "1"

        # .next

        # 	ld [hli], a

        # 	ld [hl], "@"

        self.HL = MonWasStoredText
        # self.PrintText()
        # Jump to BillsPCMenu
        # 

        # LABEL: BillsPCWithdraw
        self.A = [wBoxCount]
        self.A = self.A & self.A
        # Jump to nz, .boxNotEmpty
        self.HL = NoMonText
        # self.PrintText()
        # Jump to BillsPCMenu
        # .boxNotEmpty

        self.A = [wPartyCount]
        # Compare A with PARTY_LENGTH
        # Jump to nz, .partyNotFull
        self.HL = CantTakeMonText
        # self.PrintText()
        # Jump to BillsPCMenu
        # .partyNotFull

        self.HL = wBoxCount
        # self.DisplayMonListMenu()
        # Jump to c, BillsPCMenu
        # self.DisplayDepositWithdrawMenu()
        # Jump to nc, BillsPCMenu
        self.A = [wWhichPokemon]
        self.HL = wBoxMonNicks
        # self.GetPartyMonName()
        self.A = [wCurPartySpecies]
        # self.GetCryData()
        # self.PlaySoundWaitForCurrent()
        self.A = 0  #  BOX_TO_PARTY
        # 	ld [wMoveMonType], a

        # self.MoveMon()
        self.A = 1
        # 	ld [wRemoveMonFromBox], a

        # self.RemovePokemon()
        # self.WaitForSoundToFinish()
        self.HL = MonIsTakenOutText
        # self.PrintText()
        # Jump to BillsPCMenu
        # 

        # LABEL: BillsPCRelease
        self.A = [wBoxCount]
        self.A = self.A & self.A
        # Jump to nz, .loop
        self.HL = NoMonText
        # self.PrintText()
        # Jump to BillsPCMenu
        # .loop

        self.HL = wBoxCount
        # self.DisplayMonListMenu()
        # Jump to c, BillsPCMenu
        self.HL = OnceReleasedText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .loop
        self.A = (self.A + 1) & 0xFF
        # 	ld [wRemoveMonFromBox], a

        # self.RemovePokemon()
        # self.WaitForSoundToFinish()
        self.A = [wCurPartySpecies]
        # self.PlayCry()
        self.HL = MonWasReleasedText
        # self.PrintText()
        # Jump to BillsPCMenu
        # 

        # LABEL: BillsPCChangeBox
        # 	farcall ChangeBox

        # Jump to BillsPCMenu
        # 

        # LABEL: DisplayMonListMenu
        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        self.A = 0
        # 	ld [wPrintItemPrices], a

        # 	ld [wListMenuID], a

        self.A = (self.A + 1) & 0xFF  #  MONSTER_NAME
        # 	ld [wNameListType], a

        self.A = [wPartyAndBillsPCSavedMenuItem]
        # 	ld [wCurrentMenuItem], a

        # self.DisplayListMenuID()
        self.A = [wCurrentMenuItem]
        # 	ld [wPartyAndBillsPCSavedMenuItem], a

        return
        # 

        # LABEL: BillsPCMenuText
        # 	db   "WITHDRAW <PKMN>"

        # 	next "DEPOSIT <PKMN>"

        # 	next "RELEASE <PKMN>"

        # 	next "CHANGE BOX"

        # 	next "SEE YA!"

        # 	db "@"

        # 

        # LABEL: BoxNoPCText
        # 	db "BOX No.@"

        # 

        # LABEL: KnowsHMMove:
        # ; returns whether mon with party index [wWhichPokemon] knows an HM move

        self.HL = wPartyMon1Moves
        self.BC = wPartyMon2 - wPartyMon1
        # Jump to .next
        # ; unreachable

        self.HL = wBoxMon1Moves
        self.BC = wBoxMon2 - wBoxMon1
        # .next

        self.A = [wWhichPokemon]
        # self.AddNTimes()
        self.B = NUM_MOVES
        # .loop

        self.A = [hli]
        # Stack operation: push hl
        # Stack operation: push bc
        self.HL = HMMoveArray
        self.DE = 1
        # self.IsInArray()
        # Stack operation: pop bc
        # Stack operation: pop hl
        # 	ret c

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        self.A = self.A & self.A
        return
        # 

        # LABEL: HMMoveArray
        # INCLUDE "data/moves/hm_moves.asm"

        # 

        # LABEL: DisplayDepositWithdrawMenu
        # 	hlcoord 9, 10

        self.B = 6
        self.C = 9
        # self.TextBoxBorder()
        self.A = [wParentMenuItem]
        self.A = self.A & self.A  #  was the Deposit or Withdraw item selected in the parent menu?
        self.DE = DepositPCText
        # Jump to nz, .next
        self.DE = WithdrawPCText
        # .next

        # 	hlcoord 11, 12

        # self.PlaceString()
        # 	hlcoord 11, 14

        self.DE = StatsCancelPCText
        # self.PlaceString()
        self.HL = wTopMenuItemY
        self.A = 12
        # 	ld [hli], a ; wTopMenuItemY

        self.A = 10
        # 	ld [hli], a ; wTopMenuItemX

        self.A = 0
        # 	ld [hli], a ; wCurrentMenuItem

        self.HL = (self.HL + 1) & 0xFF
        self.A = 2
        # 	ld [hli], a ; wMaxMenuItem

        self.A = PAD_A | PAD_B
        # 	ld [hli], a ; wMenuWatchedKeys

        self.A = 0
        # 	ld [hl], a ; wLastMenuItem

        self.HL = wListScrollOffset
        # 	ld [hli], a ; wListScrollOffset

        # 	ld [hl], a ; wMenuWatchMovingOutOfBounds

        # 	ld [wPlayerMonNumber], a

        # 	ld [wPartyAndBillsPCSavedMenuItem], a

        # .loop

        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, .exit
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, .choseDepositWithdraw
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .viewStats
        # .exit

        self.A = self.A & self.A
        return
        # .choseDepositWithdraw

        # 	scf

        return
        # .viewStats

        # self.SaveScreenTilesToBuffer1()
        self.A = [wParentMenuItem]
        self.A = self.A & self.A
        self.A = PLAYER_PARTY_DATA
        # Jump to nz, .next2
        self.A = BOX_DATA
        # .next2

        # 	ld [wMonDataLocation], a

        # 	predef StatusScreen

        # 	predef StatusScreen2

        # self.LoadScreenTilesFromBuffer1()
        # self.ReloadTilesetTilePatterns()
        # self.RunDefaultPaletteCommand()
        # self.LoadGBPal()
        # Jump to .loop
        # 

        # DepositPCText:  db "DEPOSIT@"

        # WithdrawPCText: db "WITHDRAW@"

        # LABEL: StatsCancelPCText
        # 	db   "STATS"

        # 	next "CANCEL@"

        # 

        # LABEL: SwitchOnText
        # 	text_far _SwitchOnText

        # 	text_end

        # 

        # LABEL: WhatText
        # 	text_far _WhatText

        # 	text_end

        # 

        # LABEL: DepositWhichMonText
        # 	text_far _DepositWhichMonText

        # 	text_end

        # 

        # LABEL: MonWasStoredText
        # 	text_far _MonWasStoredText

        # 	text_end

        # 

        # LABEL: CantDepositLastMonText
        # 	text_far _CantDepositLastMonText

        # 	text_end

        # 

        # LABEL: BoxFullText
        # 	text_far _BoxFullText

        # 	text_end

        # 

        # LABEL: MonIsTakenOutText
        # 	text_far _MonIsTakenOutText

        # 	text_end

        # 

        # LABEL: NoMonText
        # 	text_far _NoMonText

        # 	text_end

        # 

        # LABEL: CantTakeMonText
        # 	text_far _CantTakeMonText

        # 	text_end

        # 

        # LABEL: ReleaseWhichMonText
        # 	text_far _ReleaseWhichMonText

        # 	text_end

        # 

        # LABEL: OnceReleasedText
        # 	text_far _OnceReleasedText

        # 	text_end

        # 

        # LABEL: MonWasReleasedText
        # 	text_far _MonWasReleasedText

        # 	text_end

        # 

        # LABEL: CableClubLeftGameboy:
        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_EXTERNAL_CLOCK
        # 	ret z

        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_RIGHT
        # 	ret nz

        self.A = [wCurMap]
        # Compare A with TRADE_CENTER
        self.A = LINK_STATE_START_TRADE
        # Jump to z, .next
        self.A = (self.A + 1) & 0xFF  #  LINK_STATE_START_BATTLE
        # .next

        # 	ld [wLinkState], a

        # self.EnableAutoTextBoxDrawing()
        # 	tx_pre_jump JustAMomentText

        # 

        # LABEL: CableClubRightGameboy:
        # 	ldh a, [hSerialConnectionStatus]

        # Compare A with USING_INTERNAL_CLOCK
        # 	ret z

        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_LEFT
        # 	ret nz

        self.A = [wCurMap]
        # Compare A with TRADE_CENTER
        self.A = LINK_STATE_START_TRADE
        # Jump to z, .next
        self.A = (self.A + 1) & 0xFF  #  LINK_STATE_START_BATTLE
        # .next

        # 	ld [wLinkState], a

        # self.EnableAutoTextBoxDrawing()
        # 	tx_pre_jump JustAMomentText

        # 

        # LABEL: JustAMomentText:
        # 	text_far _JustAMomentText

        # 	text_end

        # 

        # LABEL: UnusedOpenBillsPC
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with SPRITE_FACING_UP
        # 	ret nz

        # self.EnableAutoTextBoxDrawing()
        # 	tx_pre_jump OpenBillsPCText

        # 

        # LABEL: OpenBillsPCText:
        # 	script_bills_pc


