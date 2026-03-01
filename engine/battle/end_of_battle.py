class Z80_engine_battle_end_of_battle:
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
        # LABEL: EndOfBattle
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .notLinkBattle
        # ; link battle

        self.A = [wEnemyMonPartyPos]
        self.HL = wEnemyMon1Status
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.A = [wEnemyMonStatus]
        # 	ld [hl], a

        # self.ClearScreen()
        # 	callfar DisplayLinkBattleVersusTextBox

        self.A = [wBattleResult]
        # Compare A with $1
        self.DE = YouWinText
        # Jump to c, .placeWinOrLoseString
        self.DE = YouLoseText
        # Jump to z, .placeWinOrLoseString
        self.DE = DrawText
        # .placeWinOrLoseString

        # 	hlcoord 6, 8

        # self.PlaceString()
        self.C = 200
        # self.DelayFrames()
        # Jump to .evolution
        # .notLinkBattle

        self.A = [wBattleResult]
        self.A = self.A & self.A
        # Jump to nz, .resetVariables
        self.HL = wTotalPayDayMoney
        self.A = [hli]
        self.A = self.A | [HL]
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.A | [HL]
        # Jump to z, .evolution  #  if pay day money is 0, jump
        self.DE = wPlayerMoney + 2
        self.C = 0x3
        # 	predef AddBCDPredef

        self.HL = PickUpPayDayMoneyText
        # self.PrintText()
        # .evolution

        self.A = 0
        # 	ld [wForceEvolution], a

        # 	predef EvolutionAfterBattle

        # .resetVariables

        self.A = 0
        # 	ld [wLowHealthAlarm], a ;disable low health alarm

        # 	ld [wChannelSoundIDs + CHAN5], a

        # 	ld [wIsInBattle], a

        # 	ld [wBattleType], a

        # 	ld [wMoveMissed], a

        # 	ld [wCurOpponent], a

        # 	ld [wForcePlayerToChooseMon], a

        # 	ld [wNumRunAttempts], a

        # 	ld [wEscapedFromBattle], a

        self.HL = wPartyAndBillsPCSavedMenuItem
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wListScrollOffset], a

        self.HL = wPlayerStatsToDouble
        self.B = 0x18
        # .loop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        self.HL = wStatusFlags2
        # 	set BIT_WILD_ENCOUNTER_COOLDOWN, [hl]

        # self.WaitForSoundToFinish()
        # self.GBPalWhiteOut()
        self.A = 0xff
        # 	ld [wDestinationWarpID], a

        return
        # 

        # LABEL: YouWinText
        # 	db "YOU WIN@"

        # 

        # LABEL: YouLoseText
        # 	db "YOU LOSE@"

        # 

        # LABEL: DrawText
        # 	db "  DRAW@"

        # 

        # LABEL: PickUpPayDayMoneyText
        # 	text_far _PickUpPayDayMoneyText

        # 	text_end


