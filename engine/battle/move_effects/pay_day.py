class Z80_engine_battle_move_effects_pay_day:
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
        # LABEL: PayDayEffect_
        self.A = 0
        self.HL = wPayDayMoney
        # 	ld [hli], a

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wBattleMonLevel]
        # Jump to z, .payDayEffect
        self.A = [wEnemyMonLevel]
        # .payDayEffect

        # ; level * 2

        # 	add a

        # 	ldh [hDividend + 3], a

        self.A = 0
        # 	ldh [hDividend], a

        # 	ldh [hDividend + 1], a

        # 	ldh [hDividend + 2], a

        # ; convert to BCD

        self.A = 100
        # 	ldh [hDivisor], a

        self.B = 0x4
        # self.Divide()
        # 	ldh a, [hQuotient + 3]

        # 	ld [hli], a ; wPayDayMoney + 1

        # 	ldh a, [hRemainder]

        # 	ldh [hDividend + 3], a

        self.A = 10
        # 	ldh [hDivisor], a

        self.B = 0x4
        # self.Divide()
        # 	ldh a, [hQuotient + 3]

        # 	swap a

        self.B = self.A
        # 	ldh a, [hRemainder]

        # 	add b

        # 	ld [hl], a ; wPayDayMoney + 2

        self.DE = wTotalPayDayMoney + 2
        self.C = 0x3
        # 	predef AddBCDPredef

        self.HL = CoinsScatteredText
        # Jump to PrintText
        # 

        # LABEL: CoinsScatteredText
        # 	text_far _CoinsScatteredText

        # 	text_end


