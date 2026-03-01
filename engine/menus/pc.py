class Z80_engine_menus_pc:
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
        # LABEL: ActivatePC:
        # self.SaveScreenTilesToBuffer2()
        self.A = SFX_TURN_ON_PC
        # self.PlaySound()
        self.HL = TurnedOnPC1Text
        # self.PrintText()
        # self.WaitForSoundToFinish()
        self.HL = wMiscFlags
        # 	set BIT_USING_GENERIC_PC, [hl]

        # self.LoadScreenTilesFromBuffer2()
        # self.Delay3()
        # LABEL: PCMainMenu
        # 	farcall DisplayPCMainMenu

        self.HL = wMiscFlags
        # 	set BIT_NO_MENU_BUTTON_SOUND, [hl]

        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, LogOff
        self.A = [wMaxMenuItem]
        # Compare A with 2
        # Jump to nz, .next  # if not 2 menu items (not counting log off) (2 occurs before you get the pokedex)
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, BillsPC  # if current menu item id is 0, it's bills pc
        # Compare A with 1
        # Jump to z, .playersPC  # if current menu item id is 1, it's players pc
        # Jump to LogOff  # otherwise, it's 2, and you're logging off
        # .next

        # Compare A with 3
        # Jump to nz, .next2  # if not 3 menu items (not counting log off) (3 occurs after you get the pokedex, before you beat the pokemon league)
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, BillsPC  # if current menu item id is 0, it's bills pc
        # Compare A with 1
        # Jump to z, .playersPC  # if current menu item id is 1, it's players pc
        # Compare A with 2
        # Jump to z, OaksPC  # if current menu item id is 2, it's oaks pc
        # Jump to LogOff  # otherwise, it's 3, and you're logging off
        # .next2

        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to z, BillsPC  # if current menu item id is 0, it's bills pc
        # Compare A with 1
        # Jump to z, .playersPC  # if current menu item id is 1, it's players pc
        # Compare A with 2
        # Jump to z, OaksPC  # if current menu item id is 2, it's oaks pc
        # Compare A with 3
        # Jump to z, PKMNLeague  # if current menu item id is 3, it's pkmnleague
        # Jump to LogOff  # otherwise, it's 4, and you're logging off
        # .playersPC

        self.HL = wMiscFlags
        # 	res BIT_NO_MENU_BUTTON_SOUND, [hl]

        # 	set BIT_USING_GENERIC_PC, [hl]

        self.A = SFX_ENTER_PC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        self.HL = AccessedMyPCText
        # self.PrintText()
        # 	farcall PlayerPC

        # Jump to ReloadMainMenu
        # LABEL: OaksPC
        self.A = SFX_ENTER_PC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # 	farcall OpenOaksPC

        # Jump to ReloadMainMenu
        # LABEL: PKMNLeague
        self.A = SFX_ENTER_PC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # 	farcall PKMNLeaguePC

        # Jump to ReloadMainMenu
        # LABEL: BillsPC
        self.A = SFX_ENTER_PC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        # 	CheckEvent EVENT_MET_BILL

        # Jump to nz, .billsPC  # if you've met bill, use that bill's instead of someone's
        self.HL = AccessedSomeonesPCText
        # Jump to .printText
        # .billsPC

        self.HL = AccessedBillsPCText
        # .printText

        # self.PrintText()
        # 	farcall BillsPC_

        # LABEL: ReloadMainMenu
        self.A = 0
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        # self.ReloadMapData()
        # self.UpdateSprites()
        # Jump to PCMainMenu
        # LABEL: LogOff
        self.A = SFX_TURN_OFF_PC
        # self.PlaySound()
        # self.WaitForSoundToFinish()
        self.HL = wMiscFlags
        # 	res BIT_USING_GENERIC_PC, [hl]

        # 	res BIT_NO_MENU_BUTTON_SOUND, [hl]

        return
        # 

        # LABEL: TurnedOnPC1Text
        # 	text_far _TurnedOnPC1Text

        # 	text_end

        # 

        # LABEL: AccessedBillsPCText
        # 	text_far _AccessedBillsPCText

        # 	text_end

        # 

        # LABEL: AccessedSomeonesPCText
        # 	text_far _AccessedSomeonesPCText

        # 	text_end

        # 

        # LABEL: AccessedMyPCText
        # 	text_far _AccessedMyPCText

        # 	text_end

        # 

        # ; removes one of the specified item ID [hItemToRemoveID] from bag (if existent)

        # LABEL: RemoveItemByID:
        self.HL = wBagItems
        # 	ldh a, [hItemToRemoveID]

        self.B = self.A
        self.A = 0
        # 	ldh [hItemToRemoveIndex], a

        # .loop

        self.A = [hli]
        # Compare A with -1  #  reached terminator?
        # 	ret z

        # Compare A with b
        # Jump to z, .foundItem
        self.HL = (self.HL + 1) & 0xFF
        # 	ldh a, [hItemToRemoveIndex]

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hItemToRemoveIndex], a

        # Jump to .loop
        # .foundItem

        self.A = 0x1
        # 	ld [wItemQuantity], a

        # 	ldh a, [hItemToRemoveIndex]

        # 	ld [wWhichPokemon], a

        self.HL = wNumBagItems
        # Jump to RemoveItemFromInventory

