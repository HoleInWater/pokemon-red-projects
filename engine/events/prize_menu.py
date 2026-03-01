class Z80_engine_events_prize_menu:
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
        # LABEL: CeladonPrizeMenu:
        self.B = COIN_CASE
        # self.IsItemInBag()
        # Jump to nz, .havingCoinCase
        self.HL = RequireCoinCaseText
        # Jump to PrintText
        # .havingCoinCase

        self.HL = wStatusFlags5
        # 	set BIT_NO_TEXT_DELAY, [hl]

        self.HL = ExchangeCoinsForPrizesText
        # self.PrintText()
        # ; the following are the menu settings

        self.A = 0
        # 	ld [wCurrentMenuItem], a

        # 	ld [wLastMenuItem], a

        self.A = PAD_A | PAD_B
        # 	ld [wMenuWatchedKeys], a

        self.A = 0x03
        # 	ld [wMaxMenuItem], a

        self.A = 0x04
        # 	ld [wTopMenuItemY], a

        self.A = 0x01
        # 	ld [wTopMenuItemX], a

        # self.PrintPrizePrice()
        # 	hlcoord 0, 2

        self.B = 8
        self.C = 16
        # self.TextBoxBorder()
        # self.GetPrizeMenuId()
        # self.UpdateSprites()
        self.HL = WhichPrizeText
        # self.PrintText()
        # self.HandleMenuInput()  #  menu choice handler
        # 	bit B_PAD_B, a

        # Jump to nz, .noChoice
        self.A = [wCurrentMenuItem]
        # Compare A with 3  #  "NO,THANKS" choice
        # Jump to z, .noChoice
        # self.HandlePrizeChoice()
        # .noChoice

        self.HL = wStatusFlags5
        # 	res BIT_NO_TEXT_DELAY, [hl]

        return
        # 

        # LABEL: RequireCoinCaseText
        # 	text_far _RequireCoinCaseText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: ExchangeCoinsForPrizesText
        # 	text_far _ExchangeCoinsForPrizesText

        # 	text_end

        # 

        # LABEL: WhichPrizeText
        # 	text_far _WhichPrizeText

        # 	text_end

        # 

        # LABEL: GetPrizeMenuId
        # ; determine which one among the three prize texts has been selected using the text ID (stored in [hTextID])

        # ; prize texts' IDs are TEXT_GAMECORNERPRIZEROOM_PRIZE_VENDOR_1-TEXT_GAMECORNERPRIZEROOM_PRIZE_VENDOR_3

        # ; load the three prizes at wPrize1-wPrice3

        # ; load the three prices at wPrize1Price-wPrize3Price

        # ; display the three prizes' names, distinguishing between Pokemon names and item names (specifically TMs)

        # 	ldh a, [hTextID]

        self.A = (self.A - TEXT_GAMECORNERPRIZEROOM_PRIZE_VENDOR_1) & 0xFF
        # 	ld [wWhichPrizeWindow], a ; prize texts' relative ID (i.e. 0-2)

        # 	add a

        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = PrizeDifferentMenuPtrs
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.D = [hl]
        self.E = self.A
        self.HL = (self.HL + 1) & 0xFF
        # Stack operation: push hl
        self.HL = wPrize1
        # self.CopyString()
        # Stack operation: pop hl
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.DE = wPrize1Price
        self.BC = 6
        # self.CopyData()
        self.A = [wWhichPrizeWindow]
        # Compare A with 2  #  is TM_menu?
        # Jump to nz, .putMonName
        self.A = [wPrize1]
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # 	hlcoord 2, 4

        # self.PlaceString()
        self.A = [wPrize2]
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # 	hlcoord 2, 6

        # self.PlaceString()
        self.A = [wPrize3]
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        # 	hlcoord 2, 8

        # self.PlaceString()
        # Jump to .putNoThanksText
        # .putMonName

        self.A = [wPrize1]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        # 	hlcoord 2, 4

        # self.PlaceString()
        self.A = [wPrize2]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        # 	hlcoord 2, 6

        # self.PlaceString()
        self.A = [wPrize3]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        # 	hlcoord 2, 8

        # self.PlaceString()
        # .putNoThanksText

        # 	hlcoord 2, 10

        self.DE = NoThanksText
        # self.PlaceString()
        # ; put prices on the right side of the textbox

        self.DE = wPrize1Price
        # 	hlcoord 13, 5

        self.C = 2 | LEADING_ZEROES
        # self.PrintBCDNumber()
        self.DE = wPrize2Price
        # 	hlcoord 13, 7

        self.C = 2 | LEADING_ZEROES
        # self.PrintBCDNumber()
        self.DE = wPrize3Price
        # 	hlcoord 13, 9

        self.C = 2 | LEADING_ZEROES
        # Jump to PrintBCDNumber
        # 

        # INCLUDE "data/events/prizes.asm"

        # 

        # LABEL: PrintPrizePrice
        # 	hlcoord 11, 0

        self.B = 1
        self.C = 7
        # self.TextBoxBorder()
        # self.UpdateSprites()
        # 	hlcoord 12, 0

        self.DE = .CoinString
        # self.PlaceString()
        # 	hlcoord 13, 1

        self.DE = .SixSpacesString
        # self.PlaceString()
        # 	hlcoord 13, 1

        self.DE = wPlayerCoins
        self.C = 2 | LEADING_ZEROES
        # self.PrintBCDNumber()
        return
        # 

        # LABEL: .CoinString
        # 	db "COIN@"

        # 

        # LABEL: .SixSpacesString
        # 	db "      @"

        # 

        # LABEL: LoadCoinsToSubtract
        self.A = [wWhichPrize]
        # 	add a

        self.D = 0
        self.E = self.A
        self.HL = wPrize1Price
        self.HL = (self.HL + DE) & 0xFF  #  get selected prize's price
        self.A = 0
        # 	ldh [hUnusedCoinsByte], a

        self.A = [hli]
        # 	ldh [hCoins], a

        self.A = [hl]
        # 	ldh [hCoins + 1], a

        return
        # 

        # LABEL: HandlePrizeChoice
        self.A = [wCurrentMenuItem]
        # 	ld [wWhichPrize], a

        self.D = 0
        self.E = self.A
        self.HL = wPrize1
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        # 	ld [wNamedObjectIndex], a

        self.A = [wWhichPrizeWindow]
        # Compare A with 2  #  is prize a TM?
        # Jump to nz, .getMonName
        # self.GetItemName()
        # Jump to .givePrize
        # .getMonName

        # self.GetMonName()
        # .givePrize

        self.HL = SoYouWantPrizeTextPtr
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]  #  yes/no answer (Y=0, N=1)
        self.A = self.A & self.A
        # Jump to nz, .printOhFineThen
        # self.LoadCoinsToSubtract()
        # self.HasEnoughCoins()
        # Jump to c, .notEnoughCoins
        self.A = [wWhichPrizeWindow]
        # Compare A with 2  #  is prize a TM?
        # Jump to nz, .giveMon
        self.A = [wNamedObjectIndex]
        self.B = self.A
        self.A = 1
        self.C = self.A
        # self.GiveItem()
        # Jump to nc, .bagFull
        # Jump to .subtractCoins
        # .giveMon

        self.A = [wNamedObjectIndex]
        # 	ld [wCurPartySpecies], a

        # Stack operation: push af
        # self.GetPrizeMonLevel()
        self.C = self.A
        # Stack operation: pop af
        self.B = self.A
        # self.GivePokemon()
        # 

        # ; If either the party or box was full, wait after displaying message.

        # Stack operation: push af
        self.A = [wAddedToParty]
        self.A = self.A & self.A
        # self.z, WaitForTextScrollButtonPress()
        # Stack operation: pop af
        # 

        # ; If the mon couldn't be given to the player (because both the party and box

        # ; were full), return without subtracting coins.

        # 	ret nc

        # 

        # .subtractCoins

        # self.LoadCoinsToSubtract()
        self.HL = hCoins + 1
        self.DE = wPlayerCoins + 1
        self.C = 0x02  #  how many bytes
        # 	predef SubBCDPredef

        # Jump to PrintPrizePrice
        # .bagFull

        self.HL = PrizeRoomBagIsFullTextPtr
        # Jump to PrintText
        # .notEnoughCoins

        self.HL = SorryNeedMoreCoinsText
        # Jump to PrintText
        # .printOhFineThen

        self.HL = OhFineThenTextPtr
        # Jump to PrintText
        # 

        # LABEL: UnknownPrizeData
        # ; XXX what's this?

        # 	db $00,$01,$00,$01,$00,$01,$00,$00,$01

        # 

        # LABEL: HereYouGoTextPtr
        # 	text_far _HereYouGoText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: SoYouWantPrizeTextPtr
        # 	text_far _SoYouWantPrizeText

        # 	text_end

        # 

        # LABEL: SorryNeedMoreCoinsText
        # 	text_far _SorryNeedMoreCoinsText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: PrizeRoomBagIsFullTextPtr
        # 	text_far _OopsYouDontHaveEnoughRoomText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: OhFineThenTextPtr
        # 	text_far _OhFineThenText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: GetPrizeMonLevel
        self.A = [wCurPartySpecies]
        self.B = self.A
        self.HL = PrizeMonLevelDictionary
        # .loop

        self.A = [hli]
        # Compare A with b
        # Jump to z, .matchFound
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .matchFound

        self.A = [hl]
        # 	ld [wCurEnemyLevel], a

        return
        # 

        # INCLUDE "data/events/prize_mon_levels.asm"


