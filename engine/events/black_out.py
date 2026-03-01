class Z80_engine_events_black_out:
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
        # LABEL: ResetStatusAndHalveMoneyOnBlackout:
        # ; Reset player status on blackout.

        self.A = 0
        # 	ld [wBattleResult], a

        # 	ld [wWalkBikeSurfState], a

        # 	ld [wIsInBattle], a

        # 	ld [wMapPalOffset], a

        # 	ld [wNPCMovementScriptFunctionNum], a

        # 	ldh [hJoyHeld], a

        # 	ld [wNPCMovementScriptPointerTableNum], a

        # 	ld [wMiscFlags], a

        # 

        # 	ldh [hMoney], a

        # 	ldh [hMoney + 1], a

        # 	ldh [hMoney + 2], a

        # self.HasEnoughMoney()
        # Jump to c, .lostmoney  #  never happens
        # 

        # 	; Halve the player's money.

        self.A = [wPlayerMoney]
        # 	ldh [hMoney], a

        self.A = [wPlayerMoney + 1]
        # 	ldh [hMoney + 1], a

        self.A = [wPlayerMoney + 2]
        # 	ldh [hMoney + 2], a

        self.A = 0
        # 	ldh [hDivideBCDDivisor], a

        # 	ldh [hDivideBCDDivisor + 1], a

        self.A = 2
        # 	ldh [hDivideBCDDivisor + 2], a

        # 	predef DivideBCDPredef3

        # 	ldh a, [hDivideBCDQuotient]

        # 	ld [wPlayerMoney], a

        # 	ldh a, [hDivideBCDQuotient + 1]

        # 	ld [wPlayerMoney + 1], a

        # 	ldh a, [hDivideBCDQuotient + 2]

        # 	ld [wPlayerMoney + 2], a

        # 

        # .lostmoney

        self.HL = wStatusFlags6
        # 	set BIT_FLY_OR_DUNGEON_WARP, [hl]

        # 	res BIT_FLY_WARP, [hl]

        # 	set BIT_ESCAPE_WARP, [hl]

        self.A = PAD_BUTTONS | PAD_CTRL_PAD
        # 	ld [wJoyIgnore], a

        # 	predef_jump HealParty


