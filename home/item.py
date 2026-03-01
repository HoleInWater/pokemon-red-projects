class Z80_home_item:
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
        # ; uses an item

        # ; UseItem is used with dummy items to perform certain other functions as well

        # ; INPUT:

        # ; [wCurItem] = item ID

        # ; OUTPUT:

        # ; [wActionResultOrTookBattleTurn] = success

        # ; 00: unsuccessful

        # ; 01: successful

        # ; 02: not able to be used right now, no extra menu displayed (only certain items use this)

        # LABEL: UseItem:
        # 	farjp UseItem_

        # 

        # ; confirms the item toss and then tosses the item

        # ; INPUT:

        # ; hl = address of inventory (either wNumBagItems or wNumBoxItems)

        # ; [wCurItem] = item ID

        # ; [wWhichPokemon] = index of item within inventory

        # ; [wItemQuantity] = quantity to toss

        # ; OUTPUT:

        # ; clears carry flag if the item is tossed, sets carry flag if not

        # LABEL: TossItem:
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = BANK(TossItem_)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # self.TossItem_()
        # Stack operation: pop de
        self.A = self.D
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # ; checks if an item is a key item

        # ; INPUT:

        # ; [wCurItem] = item ID

        # ; OUTPUT:

        # ; [wIsKeyItem] = result

        # ; 00: item is not key item

        # ; 01: item is key item

        # LABEL: IsKeyItem:
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	farcall IsKeyItem_

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return

