class Z80_engine_items_get_bag_item_quantity:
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
        # LABEL: GetQuantityOfItemInBag
        # ; In: b = item ID

        # ; Out: b = how many of that item are in the bag

        # self.GetPredefRegisters()
        self.HL = wNumBagItems
        # .loop

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .notInBag
        # Compare A with b
        # Jump to nz, .loop
        self.A = [hl]
        self.B = self.A
        return
        # .notInBag

        self.B = 0
        return

