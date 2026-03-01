class Z80_data_items_use_overworld:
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
        # ; items which close the item menu when used

        # LABEL: UsableItems_CloseMenu
        # 	db ESCAPE_ROPE

        # 	db ITEMFINDER

        # 	db POKE_FLUTE

        # 	db OLD_ROD

        # 	db GOOD_ROD

        # 	db SUPER_ROD

        # 	db -1 ; end


