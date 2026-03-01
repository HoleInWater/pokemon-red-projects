class Z80_engine_events_in_game_trades:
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
        # ; TradeTextPointers1-3 indexes

        # 	const_def

        # 	const TRADETEXT_WANNA_TRADE ; 0

        # 	const TRADETEXT_NO_TRADE    ; 1

        # 	const TRADETEXT_WRONG_MON   ; 2

        # 	const TRADETEXT_THANKS      ; 3

        # 	const TRADETEXT_AFTER_TRADE ; 4

        # DEF NUM_TRADE_TEXTS EQU const_value

        # 

        # LABEL: DoInGameTradeDialogue
        # ; trigger the trade offer/action specified by wWhichTrade

        # self.SaveScreenTilesToBuffer2()
        self.HL = TradeMons
        self.A = [wWhichTrade]
        self.B = self.A
        # 	swap a

        self.A = (self.A - self.B) & 0xFF
        self.A = (self.A - self.B) & 0xFF
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        # 	ld [wInGameTradeGiveMonSpecies], a

        self.A = [hli]
        # 	ld [wInGameTradeReceiveMonSpecies], a

        self.A = [hli]
        # Stack operation: push af
        self.DE = wInGameTradeMonNick
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # Stack operation: pop af
        self.L = self.A
        self.H = 0
        self.DE = InGameTradeTextPointers
        self.HL = (self.HL + HL) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        # 	ld [wInGameTradeTextPointerTablePointer], a

        self.A = [hl]
        # 	ld [wInGameTradeTextPointerTablePointer + 1], a

        self.A = [wInGameTradeGiveMonSpecies]
        self.DE = wInGameTradeGiveMonName
        # self.InGameTrade_GetMonName()
        self.A = [wInGameTradeReceiveMonSpecies]
        self.DE = wInGameTradeReceiveMonName
        # self.InGameTrade_GetMonName()
        self.HL = wCompletedInGameTradeFlags
        self.A = [wWhichTrade]
        self.C = self.A
        self.B = FLAG_TEST
        # 	predef FlagActionPredef

        self.A = self.C
        self.A = self.A & self.A
        self.A = TRADETEXT_AFTER_TRADE
        # 	ld [wInGameTradeTextPointerTableIndex], a

        # Jump to nz, .printText
        # ; if the trade hasn't been done yet

        # 	ASSERT TRADETEXT_WANNA_TRADE == 0

        self.A = 0
        # 	ld [wInGameTradeTextPointerTableIndex], a

        # self..printText()
        self.A = TRADETEXT_NO_TRADE
        # 	ld [wInGameTradeTextPointerTableIndex], a

        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        # Jump to nz, .printText
        # self.InGameTrade_DoTrade()
        # Jump to c, .printText
        self.HL = TradedForText
        # self.PrintText()
        # .printText

        self.HL = wInGameTradeTextPointerTableIndex
        self.A = [hld]  #  wInGameTradeTextPointerTableIndex
        self.E = self.A
        self.D = 0
        self.A = [hld]  #  wInGameTradeTextPointerTablePointer + 1
        self.L = [hl]  #  wInGameTradeTextPointerTablePointer
        self.H = self.A
        self.HL = (self.HL + DE) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Jump to PrintText
        # 

        # ; copies name of species a to hl

        # LABEL: InGameTrade_GetMonName
        # Stack operation: push de
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.HL = wNameBuffer
        # Stack operation: pop de
        self.BC = 0xNAME_LENGT
        # Jump to CopyData
        # 

        # INCLUDE "data/events/trades.asm"

        # 

        # LABEL: InGameTrade_DoTrade
        self.A = 0  #  NORMAL_PARTY_MENU
        # 	ld [wPartyMenuTypeOrMessageID], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wUpdateSpritesEnabled], a

        # self.DisplayPartyMenu()
        # Stack operation: push af
        # self.InGameTrade_RestoreScreen()
        # Stack operation: pop af
        self.A = TRADETEXT_NO_TRADE
        # Jump to c, .tradeFailed  #  jump if the player didn't select a pokemon
        self.A = [wInGameTradeGiveMonSpecies]
        self.B = self.A
        self.A = [wCurPartySpecies]
        # Compare A with b
        self.A = TRADETEXT_WRONG_MON
        # Jump to nz, .tradeFailed  #  jump if the selected mon's species is not the required one
        self.A = [wWhichPokemon]
        self.HL = wPartyMon1Level
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.A = [hl]
        # 	ld [wCurEnemyLevel], a

        self.HL = wCompletedInGameTradeFlags
        self.A = [wWhichTrade]
        self.C = self.A
        self.B = FLAG_SET
        # 	predef FlagActionPredef

        self.HL = ConnectCableText
        # self.PrintText()
        self.A = [wWhichPokemon]
        # Stack operation: push af
        self.A = [wCurEnemyLevel]
        # Stack operation: push af
        # self.LoadHpBarAndStatusTilePatterns()
        # self.InGameTrade_PrepareTradeData()
        # 	predef InternalClockTradeAnim

        # Stack operation: pop af
        # 	ld [wCurEnemyLevel], a

        # Stack operation: pop af
        # 	ld [wWhichPokemon], a

        self.A = [wInGameTradeReceiveMonSpecies]
        # 	ld [wCurPartySpecies], a

        self.A = 0
        # 	ld [wMonDataLocation], a ; not used

        # 	ld [wRemoveMonFromBox], a

        # self.RemovePokemon()
        self.A = 0x80  #  prevent the player from naming the mon
        # 	ld [wMonDataLocation], a

        # self.AddPartyMon()
        # self.InGameTrade_CopyDataToReceivedMon()
        # 	callfar InGameTrade_CheckForTradeEvo

        # self.ClearScreen()
        # self.InGameTrade_RestoreScreen()
        # 	farcall RedrawMapView

        self.A = self.A & self.A
        self.A = TRADETEXT_THANKS
        # Jump to .tradeSucceeded
        # .tradeFailed

        # 	scf

        # .tradeSucceeded

        # 	ld [wInGameTradeTextPointerTableIndex], a

        return
        # 

        # LABEL: InGameTrade_RestoreScreen
        # self.GBPalWhiteOutWithDelay3()
        # self.RestoreScreenTilesAndReloadTilePatterns()
        # self.ReloadTilesetTilePatterns()
        # self.LoadScreenTilesFromBuffer2()
        # self.Delay3()
        # self.LoadGBPal()
        self.C = 10
        # self.DelayFrames()
        # 	farjp LoadWildData

        # 

        # LABEL: InGameTrade_PrepareTradeData
        self.HL = wTradedPlayerMonSpecies
        self.A = [wInGameTradeGiveMonSpecies]
        # 	ld [hli], a ; wTradedPlayerMonSpecies

        self.A = [wInGameTradeReceiveMonSpecies]
        # 	ld [hl], a ; wTradedEnemyMonSpecies

        self.HL = wPartyMonOT
        self.BC = 0xNAME_LENGT
        self.A = [wWhichPokemon]
        # self.AddNTimes()
        self.DE = wTradedPlayerMonOT
        self.BC = 0xNAME_LENGT
        # self.InGameTrade_CopyData()
        self.HL = InGameTrade_TrainerString
        self.DE = wTradedEnemyMonOT
        # self.InGameTrade_CopyData()
        self.DE = wLinkEnemyTrainerName
        # self.InGameTrade_CopyData()
        self.HL = wPartyMon1OTID
        self.BC = wPartyMon2 - wPartyMon1
        self.A = [wWhichPokemon]
        # self.AddNTimes()
        self.DE = wTradedPlayerMonOTID
        self.BC = 0x2
        # self.InGameTrade_CopyData()
        # self.Random()
        self.HL = hRandomAdd
        self.DE = wTradedEnemyMonOTID
        # Jump to CopyData
        # 

        # LABEL: InGameTrade_CopyData
        # Stack operation: push hl
        # Stack operation: push bc
        # self.CopyData()
        # Stack operation: pop bc
        # Stack operation: pop hl
        return
        # 

        # LABEL: InGameTrade_CopyDataToReceivedMon
        self.HL = wPartyMonNicks
        self.BC = 0xNAME_LENGT
        # self.InGameTrade_GetReceivedMonPointer()
        self.HL = wInGameTradeMonNick
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wPartyMonOT
        self.BC = 0xNAME_LENGT
        # self.InGameTrade_GetReceivedMonPointer()
        self.HL = InGameTrade_TrainerString
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.HL = wPartyMon1OTID
        self.BC = wPartyMon2 - wPartyMon1
        # self.InGameTrade_GetReceivedMonPointer()
        self.HL = wTradedEnemyMonOTID
        self.BC = 0x2
        # Jump to CopyData
        # 

        # ; the received mon's index is (partyCount - 1),

        # ; so this adds bc to hl (partyCount - 1) times and moves the result to de

        # LABEL: InGameTrade_GetReceivedMonPointer
        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        # self.AddNTimes()
        self.E = self.L
        self.D = self.H
        return
        # 

        # LABEL: InGameTrade_TrainerString
        # 	dname "<TRAINER>", NAME_LENGTH

        # 

        # LABEL: InGameTradeTextPointers
        # ; entries correspond to TRADE_DIALOGSET_* constants

        # 	table_width 2

        # 	dw TradeTextPointers1

        # 	dw TradeTextPointers2

        # 	dw TradeTextPointers3

        # 	assert_table_length NUM_TRADE_DIALOGSETS

        # 

        # LABEL: TradeTextPointers1
        # 	table_width 2

        # 	dw WannaTrade1Text

        # 	dw NoTrade1Text

        # 	dw WrongMon1Text

        # 	dw Thanks1Text

        # 	dw AfterTrade1Text

        # 	assert_table_length NUM_TRADE_TEXTS

        # 

        # LABEL: TradeTextPointers2
        # 	table_width 2

        # 	dw WannaTrade2Text

        # 	dw NoTrade2Text

        # 	dw WrongMon2Text

        # 	dw Thanks2Text

        # 	dw AfterTrade2Text

        # 	assert_table_length NUM_TRADE_TEXTS

        # 

        # LABEL: TradeTextPointers3
        # 	table_width 2

        # 	dw WannaTrade3Text

        # 	dw NoTrade3Text

        # 	dw WrongMon3Text

        # 	dw Thanks3Text

        # 	dw AfterTrade3Text

        # 	assert_table_length NUM_TRADE_TEXTS

        # 

        # LABEL: ConnectCableText
        # 	text_far _ConnectCableText

        # 	text_end

        # 

        # LABEL: TradedForText
        # 	text_far _TradedForText

        # 	sound_get_key_item

        # 	text_pause

        # 	text_end

        # 

        # LABEL: WannaTrade1Text
        # 	text_far _WannaTrade1Text

        # 	text_end

        # 

        # LABEL: NoTrade1Text
        # 	text_far _NoTrade1Text

        # 	text_end

        # 

        # LABEL: WrongMon1Text
        # 	text_far _WrongMon1Text

        # 	text_end

        # 

        # LABEL: Thanks1Text
        # 	text_far _Thanks1Text

        # 	text_end

        # 

        # LABEL: AfterTrade1Text
        # 	text_far _AfterTrade1Text

        # 	text_end

        # 

        # LABEL: WannaTrade2Text
        # 	text_far _WannaTrade2Text

        # 	text_end

        # 

        # LABEL: NoTrade2Text
        # 	text_far _NoTrade2Text

        # 	text_end

        # 

        # LABEL: WrongMon2Text
        # 	text_far _WrongMon2Text

        # 	text_end

        # 

        # LABEL: Thanks2Text
        # 	text_far _Thanks2Text

        # 	text_end

        # 

        # LABEL: AfterTrade2Text
        # 	text_far _AfterTrade2Text

        # 	text_end

        # 

        # LABEL: WannaTrade3Text
        # 	text_far _WannaTrade3Text

        # 	text_end

        # 

        # LABEL: NoTrade3Text
        # 	text_far _NoTrade3Text

        # 	text_end

        # 

        # LABEL: WrongMon3Text
        # 	text_far _WrongMon3Text

        # 	text_end

        # 

        # LABEL: Thanks3Text
        # 	text_far _Thanks3Text

        # 	text_end

        # 

        # LABEL: AfterTrade3Text
        # 	text_far _AfterTrade3Text

        # 	text_end


