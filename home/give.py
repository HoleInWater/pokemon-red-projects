class Z80_home_give:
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
        # LABEL: GiveItem:
        # ; Give player quantity c of item b,

        # ; and copy the item's name to wStringBuffer.

        # ; Return carry on success.

        self.A = self.B
        # 	ld [wNamedObjectIndex], a

        # 	ld [wCurItem], a

        self.A = self.C
        # 	ld [wItemQuantity], a

        self.HL = wNumBagItems
        # self.AddItemToInventory()
        # 	ret nc

        # self.GetItemName()
        # self.CopyToStringBuffer()
        # 	scf

        return
        # 

        # LABEL: GivePokemon:
        # ; Give the player monster b at level c.

        self.A = self.B
        # 	ld [wCurPartySpecies], a

        self.A = self.C
        # 	ld [wCurEnemyLevel], a

        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # 	farjp _GivePokemon


