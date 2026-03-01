class Z80_home_item_price:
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
        # LABEL: GetItemPrice:
        # ; Stores item's price as BCD at hItemPrice (3 bytes)

        # ; Input: [wCurItem] = item id

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = [wListMenuID]
        # Compare A with MOVESLISTMENU
        self.A = BANK(ItemPrices)
        # Jump to nz, .ok
        self.A = 0xf  #  hardcoded Bank
        # .ok

        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.HL = wItemPrices
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.A = [wCurItem]
        # Compare A with HM01
        # Jump to nc, .getTMPrice
        self.BC = 0x3
        # .loop

        self.HL = (self.HL + BC) & 0xFF
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        self.HL = (self.HL - 1) & 0xFF
        self.A = [hld]
        # 	ldh [hItemPrice + 2], a

        self.A = [hld]
        # 	ldh [hItemPrice + 1], a

        self.A = [hl]
        # 	ldh [hItemPrice], a

        # Jump to .done
        # .getTMPrice

        self.A = BANK(GetMachinePrice)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.GetMachinePrice()
        # .done

        self.DE = hItemPrice
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return

