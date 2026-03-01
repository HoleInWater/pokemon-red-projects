class Z80_home_inventory:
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

        # LABEL: SubtractAmountPaidFromMoney:
        # 	farjp SubtractAmountPaidFromMoney_

        # 

        # ; adds the amount the player sold to their money

        # LABEL: AddAmountSoldToMoney:
        self.DE = wPlayerMoney + 2
        self.HL = hMoney + 2  #  total price of items
        self.C = 3  #  length of money in bytes
        # 	predef AddBCDPredef ; add total price to money

        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()  #  redraw money text box
        self.A = SFX_PURCHASE
        # self.PlaySoundWaitForCurrent()
        # Jump to WaitForSoundToFinish
        # 

        # ; function to remove an item (in varying quantities) from the player's bag or PC box

        # ; INPUT:

        # ; HL = address of inventory (either wNumBagItems or wNumBoxItems)

        # ; [wWhichPokemon] = index (within the inventory) of the item to remove

        # ; [wItemQuantity] = quantity to remove

        # LABEL: RemoveItemFromInventory:
        # 	homecall RemoveItemFromInventory_

        return
        # 

        # ; function to add an item (in varying quantities) to the player's bag or PC box

        # ; INPUT:

        # ; HL = address of inventory (either wNumBagItems or wNumBoxItems)

        # ; [wCurItem] = item ID

        # ; [wItemQuantity] = item quantity

        # ; sets carry flag if successful, unsets carry flag if unsuccessful

        # LABEL: AddItemToInventory:
        # Stack operation: push bc
        # 	homecall_sf AddItemToInventory_

        # Stack operation: pop bc
        return

