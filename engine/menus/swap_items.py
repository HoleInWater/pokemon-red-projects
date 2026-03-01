class Z80_engine_menus_swap_items:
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
        # LABEL: HandleItemListSwapping:
        self.A = [wListMenuID]
        # Compare A with ITEMLISTMENU
        # Jump to nz, DisplayListMenuIDLoop  #  only rearrange item list menus
        # Stack operation: push hl
        self.HL = wListPointer
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.HL = (self.HL + 1) & 0xFF  #  hl = beginning of list entries
        self.A = [wCurrentMenuItem]
        self.B = self.A
        self.A = [wListScrollOffset]
        # 	add b

        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF  #  hl = address of currently selected item entry
        self.A = [hl]
        # Stack operation: pop hl
        self.A = (self.A + 1) & 0xFF
        # Jump to z, DisplayListMenuIDLoop  #  ignore attempts to swap the Cancel menu item
        self.A = [wMenuItemToSwap]  #  ID of item chosen for swapping (counts from 1)
        self.A = self.A & self.A  #  has the first item to swap already been chosen?
        # Jump to nz, .swapItems
        # ; if not, set the currently selected item as the first item

        self.A = [wCurrentMenuItem]
        self.A = (self.A + 1) & 0xFF
        self.B = self.A
        self.A = [wListScrollOffset]  #  index of top (visible) menu item within the list
        # 	add b

        # 	ld [wMenuItemToSwap], a ; ID of item chosen for swapping (counts from 1)

        self.C = 20
        # self.DelayFrames()
        # Jump to DisplayListMenuIDLoop
        # .swapItems

        self.A = [wCurrentMenuItem]
        self.A = (self.A + 1) & 0xFF
        self.B = self.A
        self.A = [wListScrollOffset]
        # 	add b

        self.B = self.A
        self.A = [wMenuItemToSwap]  #  ID of item chosen for swapping (counts from 1)
        # Compare A with b  #  is the currently selected item the same as the first item to swap?
        # Jump to z, DisplayListMenuIDLoop  #  ignore attempts to swap an item with itself
        self.A = (self.A - 1) & 0xFF
        # 	ld [wMenuItemToSwap], a ; ID of item chosen for swapping (counts from 1)

        self.C = 20
        # self.DelayFrames()
        # Stack operation: push hl
        # Stack operation: push de
        self.HL = wListPointer
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.HL = (self.HL + 1) & 0xFF  #  hl = beginning of list entries
        self.D = self.H
        self.E = self.L  #  de = beginning of list entries
        self.A = [wCurrentMenuItem]
        self.B = self.A
        self.A = [wListScrollOffset]
        # 	add b

        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF  #  hl = address of currently selected item entry
        self.A = [wMenuItemToSwap]  #  ID of item chosen for swapping (counts from 1)
        # 	add a

        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry ; de = address of first item to swap

        self.A = [de]
        self.B = self.A
        self.A = [hli]
        # Compare A with b
        # Jump to z, .swapSameItemType
        # .swapDifferentItems

        # 	ldh [hSwapItemID], a ; save second item ID

        self.A = [hld]
        # 	ldh [hSwapItemQuantity], a ; save second item quantity

        self.A = [de]
        # 	ld [hli], a ; put first item ID in second item slot

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ld [hl], a ; put first item quantity in second item slot

        # 	ldh a, [hSwapItemQuantity]

        # 	ld [de], a ; put second item quantity in first item slot

        self.DE = (self.DE - 1) & 0xFF
        # 	ldh a, [hSwapItemID]

        # 	ld [de], a ; put second item ID in first item slot

        self.A = 0
        # 	ld [wMenuItemToSwap], a ; 0 means no item is currently being swapped

        # Stack operation: pop de
        # Stack operation: pop hl
        # Jump to DisplayListMenuIDLoop
        # .swapSameItemType

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        self.B = self.A
        self.A = [de]
        # 	add b ; a = sum of both item quantities

        # Compare A with 100  #  is the sum too big for one item slot?
        # Jump to c, .combineItemSlots
        # ; swap enough items from the first slot to max out the second slot if they can't be combined

        self.A = (self.A - 99) & 0xFF
        # 	ld [de], a

        self.A = 99
        # 	ld [hl], a

        # Jump to .done
        # .combineItemSlots

        # 	ld [hl], a ; put the sum in the second item slot

        self.HL = wListPointer
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # 	dec [hl] ; decrease the number of items

        self.A = [hl]
        # 	ld [wListCount], a ; update number of items variable

        # Compare A with 1
        # Jump to nz, .skipSettingMaxMenuItemID
        # 	ld [wMaxMenuItem], a ; if the number of items is only one now, update the max menu item ID

        # .skipSettingMaxMenuItemID

        self.DE = (self.DE - 1) & 0xFF
        self.H = self.D
        self.L = self.E
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF  #  hl = address of item after first item to swap
        # .moveItemsUpLoop ; erase the first item slot and move up all the following item slots to fill the gap

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF  #  reached the $ff terminator?
        # Jump to z, .afterMovingItemsUp
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Jump to .moveItemsUpLoop
        # .afterMovingItemsUp

        self.A = 0
        # 	ld [wListScrollOffset], a

        # 	ld [wCurrentMenuItem], a

        # .done

        self.A = 0
        # 	ld [wMenuItemToSwap], a ; 0 means no item is currently being swapped

        # Stack operation: pop de
        # Stack operation: pop hl
        # Jump to DisplayListMenuIDLoop

