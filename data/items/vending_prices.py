class Z80_data_items_vending_prices:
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
        # MACRO vend_item

        # 	db \1

        # 	bcd3 \2

        # ENDM

        # 

        # LABEL: VendingPrices
        # 	; item id, price

        # 	vend_item FRESH_WATER, 200

        # 	vend_item SODA_POP,    300

        # 	vend_item LEMONADE,    350


