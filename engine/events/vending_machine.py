class Z80_engine_events_vending_machine:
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
        # LABEL: VendingMachineMenu:
        self.HL = VendingMachineText1
        # self.PrintText()
        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # self.DisplayTextBoxID()
        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 3
        # 	ld [wMaxMenuItem], a

        self.A = 5
        # 	ld [wTopMenuItemY], a

        self.A = 1
        # 	ld [wTopMenuItemX], a

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        # 	hlcoord 0, 3

        self.B = 8
        self.C = 12
        # self.TextBoxBorder()
        # self.UpdateSprites()
        # 	hlcoord 2, 5

        self.DE = DrinkText
        # self.PlaceString()
        # 	hlcoord 9, 6

        self.DE = DrinkPriceText
        # self.PlaceString()
        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        # self.HandleMenuInput()
        # 	bit B_PAD_B, a

        # Jump to nz, .notThirsty
        self.A = [wCurrentMenuItem]
        # Compare A with 3  #  chose Cancel?
        # Jump to z, .notThirsty
        self.A = 0
        # 	ldh [hMoney], a

        # 	ldh [hMoney + 2], a

        self.A = 0x2
        # 	ldh [hMoney + 1], a

        # self.HasEnoughMoney()
        # Jump to nc, .enoughMoney
        self.HL = VendingMachineText4
        # Jump to PrintText
        # .enoughMoney

        # self.LoadVendingMachineItem()
        # 	ldh a, [hVendingMachineItem]

        self.B = self.A
        self.C = 1
        # self.GiveItem()
        # Jump to nc, .BagFull
        # 

        self.B = 60  #  number of times to play the "brrrrr" sound
        # .playDeliverySound

        self.C = 2
        # self.DelayFrames()
        # Stack operation: push bc
        self.A = SFX_PUSH_BOULDER
        # self.PlaySound()
        # Stack operation: pop bc
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .playDeliverySound
        # 

        self.HL = VendingMachineText5
        # self.PrintText()
        self.HL = hVendingMachinePrice + 2
        self.DE = wPlayerMoney + 2
        self.C = 0x3
        # 	predef SubBCDPredef

        self.A = MONEY_BOX
        # 	ld [wTextBoxID], a

        # Jump to DisplayTextBoxID
        # .BagFull

        self.HL = VendingMachineText6
        # Jump to PrintText
        # .notThirsty

        self.HL = VendingMachineText7
        # Jump to PrintText
        # 

        # LABEL: VendingMachineText1
        # 	text_far _VendingMachineText1

        # 	text_end

        # 

        # LABEL: DrinkText
        # 	db   "FRESH WATER"

        # 	next "SODA POP"

        # 	next "LEMONADE"

        # 	next "CANCEL@"

        # 

        # LABEL: DrinkPriceText
        # 	db   "¥200"

        # 	next "¥300"

        # 	next "¥350"

        # 	next "@"

        # 

        # LABEL: VendingMachineText4
        # 	text_far _VendingMachineText4

        # 	text_end

        # 

        # LABEL: VendingMachineText5
        # 	text_far _VendingMachineText5

        # 	text_end

        # 

        # LABEL: VendingMachineText6
        # 	text_far _VendingMachineText6

        # 	text_end

        # 

        # LABEL: VendingMachineText7
        # 	text_far _VendingMachineText7

        # 	text_end

        # 

        # LABEL: LoadVendingMachineItem
        self.HL = VendingPrices
        self.A = [wCurrentMenuItem]
        # 	add a

        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        # 	ldh [hVendingMachineItem], a

        self.A = [hli]
        # 	ldh [hVendingMachinePrice], a

        self.A = [hli]
        # 	ldh [hVendingMachinePrice + 1], a

        self.A = [hl]
        # 	ldh [hVendingMachinePrice + 2], a

        return
        # 

        # INCLUDE "data/items/vending_prices.asm"


