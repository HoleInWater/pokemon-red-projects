class Z80_engine_events_saffron_guards:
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
        # LABEL: RemoveGuardDrink:
        self.HL = GuardDrinksList
        # .drinkLoop

        self.A = [hli]
        # 	ldh [hItemToRemoveID], a

        self.A = self.A & self.A
        # 	ret z

        # Stack operation: push hl
        self.B = self.A
        # self.IsItemInBag()
        # Stack operation: pop hl
        # Jump to z, .drinkLoop
        # 	farjp RemoveItemByID

        # 

        # INCLUDE "data/items/guard_drink_items.asm"


