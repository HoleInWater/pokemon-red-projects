class Z80_home_money:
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
        # LABEL: HasEnoughMoney:
        # ; Check if the player has at least as much

        # ; money as the 3-byte BCD value at hMoney.

        self.DE = wPlayerMoney
        self.HL = hMoney
        self.C = 3
        # Jump to StringCmp
        # 

        # LABEL: HasEnoughCoins:
        # ; Check if the player has at least as many

        # ; coins as the 2-byte BCD value at hCoins.

        self.DE = wPlayerCoins
        self.HL = hCoins
        self.C = 2
        # Jump to StringCmp

