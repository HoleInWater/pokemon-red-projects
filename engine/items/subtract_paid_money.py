class Z80_engine_items_subtract_paid_money:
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
        # ; subtracts the amount the player paid from their money

        # ; OUTPUT: carry = 0(success) or 1(fail because there is not enough money)

        # LABEL: SubtractAmountPaidFromMoney_:
        self.DE = wPlayerMoney
        self.HL = hMoney  #  total price of items
        self.C = 3  #  length of money in bytes
        # self.StringCmp()
        # 	ret c

        self.DE = wPlayerMoney + 2
        self.HL = hMoney + 2  #  total price of items
        self.C = 3  #  length of money in bytes
        # 	predef SubBCDPredef ; subtract total price from money

        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  redraw money text box
        self.A = self.A & self.A
        return

