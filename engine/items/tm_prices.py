class Z80_engine_items_tm_prices:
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
        # LABEL: GetMachinePrice:
        # ; Input:  [wCurItem] = Item ID of a TM

        # ; Output: Stores the TM price at hItemPrice

        self.A = [wCurItem]
        self.A = (self.A - TM01) & 0xFF  #  underflows below 0 for HM items (before TM items)
        # 	ret c ; HMs are priceless

        self.D = self.A
        self.HL = TechnicalMachinePrices
        # 	srl a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]  #  a contains byte whose high or low nybble is the TM price (in thousands)
        # 	srl d

        # Jump to nc, .highNybbleIsPrice  #  is TM id odd?
        # 	swap a

        # .highNybbleIsPrice

        self.A = self.A & $F0
        # 	ldh [hItemPrice + 1], a

        self.A = 0
        # 	ldh [hItemPrice], a

        # 	ldh [hItemPrice + 2], a

        return
        # 

        # INCLUDE "data/items/tm_prices.asm"


