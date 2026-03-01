class Z80_engine_items_inventory:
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
        # ; function to add an item (in varying quantities) to the player's bag or PC box

        # ; INPUT:

        # ; hl = address of inventory (either wNumBagItems or wNumBoxItems)

        # ; [wCurItem] = item ID

        # ; [wItemQuantity] = item quantity

        # ; sets carry flag if successful, unsets carry flag if unsuccessful

        # LABEL: AddItemToInventory_:
        self.A = [wItemQuantity]  #  a = item quantity
        # Stack operation: push af
        # Stack operation: push bc
        # Stack operation: push de
        # Stack operation: push hl
        # Stack operation: push hl
        self.D = PC_ITEM_CAPACITY  #  how many items the PC can hold
        self.A = LOW(wNumBagItems)
        # Compare A with l
        # Jump to nz, .checkIfInventoryFull
        self.A = HIGH(wNumBagItems)
        # Compare A with h
        # Jump to nz, .checkIfInventoryFull
        # ; if the destination is the bag

        self.D = BAG_ITEM_CAPACITY  #  how many items the bag can hold
        # .checkIfInventoryFull

        self.A = [hl]
        self.A = (self.A - self.D) & 0xFF
        self.D = self.A
        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .addNewItem
        # .notAtEndOfInventory

        self.A = [hli]
        self.B = self.A  #  b = ID of current item in table
        self.A = [wCurItem]  #  a = ID of item being added
        # Compare A with b  #  does the current item in the table match the item being added?
        # Jump to z, .increaseItemQuantity  #  if so, increase the item's quantity
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with $ff  #  is it the end of the table?
        # Jump to nz, .notAtEndOfInventory
        # .addNewItem ; add an item not yet in the inventory

        # Stack operation: pop hl
        self.A = self.D
        self.A = self.A & self.A  #  is there room for a new item slot?
        # Jump to z, .done
        # ; if there is room

        # 	inc [hl] ; increment the number of items in the inventory

        self.A = [hl]  #  the number of items will be the index of the new item
        # 	add a

        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF  #  hl = address to store the item
        self.A = [wCurItem]
        # 	ld [hli], a ; store item ID

        self.A = [wItemQuantity]
        # 	ld [hli], a ; store item quantity

        # 	ld [hl], $ff ; store terminator

        # Jump to .success
        # .increaseItemQuantity ; increase the quantity of an item already in the inventory

        self.A = [wItemQuantity]
        self.B = self.A  #  b = quantity to add
        self.A = [hl]  #  a = existing item quantity
        # 	add b ; a = new item quantity

        # Compare A with 100
        # Jump to c, .storeNewQuantity  #  if the new quantity is less than 100, store it
        # ; if the new quantity is greater than or equal to 100,

        # ; try to max out the current slot and add the rest in a new slot

        self.A = (self.A - 99) & 0xFF
        # 	ld [wItemQuantity], a ; a = amount left over (to put in the new slot)

        self.A = self.D
        self.A = self.A & self.A  #  is there room for a new item slot?
        # Jump to z, .increaseItemQuantityFailed
        # ; if so, store 99 in the current slot and store the rest in a new slot

        self.A = 99
        # 	ld [hli], a

        # Jump to .notAtEndOfInventory
        # .increaseItemQuantityFailed

        # Stack operation: pop hl
        self.A = self.A & self.A
        # Jump to .done
        # .storeNewQuantity

        # 	ld [hl], a

        # Stack operation: pop hl
        # .success

        # 	scf

        # .done

        # Stack operation: pop hl
        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: pop bc
        self.A = self.B
        # 	ld [wItemQuantity], a ; restore the initial value from when the function was called

        return
        # 

        # ; function to remove an item (in varying quantities) from the player's bag or PC box

        # ; INPUT:

        # ; hl = address of inventory (either wNumBagItems or wNumBoxItems)

        # ; [wWhichPokemon] = index (within the inventory) of the item to remove

        # ; [wItemQuantity] = quantity to remove

        # LABEL: RemoveItemFromInventory_:
        # Stack operation: push hl
        self.HL = (self.HL + 1) & 0xFF
        self.A = [wWhichPokemon]  #  index (within the inventory) of the item being removed
        # 	sla a

        # 	add l

        self.L = self.A
        # Jump to nc, .noCarry
        self.H = (self.H + 1) & 0xFF
        # .noCarry

        self.HL = (self.HL + 1) & 0xFF
        self.A = [wItemQuantity]  #  quantity being removed
        self.E = self.A
        self.A = [hl]  #  a = current quantity
        self.A = (self.A - self.E) & 0xFF
        # 	ld [hld], a ; store new quantity

        # 	ld [wMaxItemQuantity], a

        self.A = self.A & self.A
        # Jump to nz, .skipMovingUpSlots
        # ; if the remaining quantity is 0,

        # ; remove the emptied item slot and move up all the following item slots

        # .moveSlotsUp

        self.E = self.L
        self.D = self.H
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF  #  de = address of the slot following the emptied one
        # .loop ; loop to move up the following slots

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        # Compare A with $ff
        # Jump to nz, .loop
        # ; update menu info

        self.A = 0
        # 	ld [wListScrollOffset], a

        # 	ld [wCurrentMenuItem], a

        # 	ld [wBagSavedMenuItem], a

        # 	ld [wSavedListScrollOffset], a

        # Stack operation: pop hl
        self.A = [hl]  #  a = number of items in inventory
        self.A = (self.A - 1) & 0xFF  #  decrement the number of items
        # 	ld [hl], a ; store new number of items

        # 	ld [wListCount], a

        # Compare A with 2
        # Jump to c, .done
        # 	ld [wMaxMenuItem], a

        # Jump to .done
        # .skipMovingUpSlots

        # Stack operation: pop hl
        # .done

        return

