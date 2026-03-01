class Z80_data_text_text_7:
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
        # LABEL: _ItemUseText001:
        # 	text "<PLAYER> used@"

        # 	text_end

        # 

        # LABEL: _ItemUseText002:
        # 	text_ram wStringBuffer

        # 	text "!"

        # 	done

        # 

        # LABEL: _GotOnBicycleText1:
        # 	text "<PLAYER> got on the@"

        # 	text_end

        # 

        # LABEL: _GotOnBicycleText2:
        # 	text_ram wStringBuffer

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _GotOffBicycleText1:
        # 	text "<PLAYER> got off@"

        # 	text_end

        # 

        # LABEL: _GotOffBicycleText2:
        # 	text "the @"

        # 	text_ram wStringBuffer

        # 	text "."

        # 	prompt

        # 

        # LABEL: _ThrewAwayItemText:
        # 	text "Threw away"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text "."

        # 	prompt

        # 

        # LABEL: _IsItOKToTossItemText:
        # 	text "Is it OK to toss"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "?"

        # 	prompt

        # 

        # LABEL: _TooImportantToTossText:
        # 	text "That's too impor-"

        # 	line "tant to toss!"

        # 	prompt

        # 

        # LABEL: _AlreadyKnowsText:
        # 	text_ram wNameBuffer

        # 	text " knows"

        # 	line "@"

        # 	text_ram wStringBuffer

        # 	text "!"

        # 	prompt

        # 

        # LABEL: _ConnectCableText:
        # 	text "Okay, connect the"

        # 	line "cable like so!"

        # 	prompt

        # 

        # LABEL: _TradedForText:
        # 	text "<PLAYER> traded"

        # 	line "@"

        # 	text_ram wInGameTradeGiveMonName

        # 	text " for"

        # 	cont "@"

        # 	text_ram wInGameTradeReceiveMonName

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _WannaTrade1Text:
        # 	text "I'm looking for"

        # 	line "@"

        # 	text_ram wInGameTradeGiveMonName

        # 	text "! Wanna"

        # 

        # 	para "trade one for"

        # 	line "@"

        # 	text_ram wInGameTradeReceiveMonName

        # 	text "? "

        # 	done

        # 

        # LABEL: _NoTrade1Text:
        # 	text "Awww!"

        # 	line "Oh well..."

        # 	done

        # 

        # LABEL: _WrongMon1Text:
        # 	text "What? That's not"

        # 	line "@"

        # 	text_ram wInGameTradeGiveMonName

        # 	text "!"

        # 

        # 	para "If you get one,"

        # 	line "come back here!"

        # 	done

        # 

        # LABEL: _Thanks1Text:
        # 	text "Hey thanks!"

        # 	done

        # 

        # LABEL: _AfterTrade1Text:
        # 	text "Isn't my old"

        # 	line "@"

        # 	text_ram wInGameTradeReceiveMonName

        # 	text " great?"

        # 	done

        # 

        # LABEL: _WannaTrade2Text:
        # 	text "Hello there! Do"

        # 	line "you want to trade"

        # 

        # 	para "your @"

        # 	text_ram wInGameTradeGiveMonName

        # 	text_start

        # 	line "for @"

        # 	text_ram wInGameTradeReceiveMonName

        # 	text "?"

        # 	done

        # 

        # LABEL: _NoTrade2Text:
        # 	text "Well, if you"

        # 	line "don't want to..."

        # 	done

        # 

        # LABEL: _WrongMon2Text:
        # 	text "Hmmm? This isn't"

        # 	line "@"

        # 	text_ram wInGameTradeGiveMonName

        # 	text "."

        # 

        # 	para "Think of me when"

        # 	line "you get one."

        # 	done

        # 

        # LABEL: _Thanks2Text:
        # 	text "Thanks!"

        # 	done

        # 

        # LABEL: _AfterTrade2Text:
        # 	text "The @"

        # 	text_ram wInGameTradeGiveMonName

        # 	text " you"

        # 	line "traded to me"

        # 

        # 	para "went and evolved!"

        # 	done

        # 

        # LABEL: _WannaTrade3Text:
        # 	text "Hi! Do you have"

        # 	line "@"

        # 	text_ram wInGameTradeGiveMonName

        # 	text "?"

        # 

        # 	para "Want to trade it"

        # 	line "for @"

        # 	text_ram wInGameTradeReceiveMonName

        # 	text "?"

        # 	done

        # 

        # LABEL: _NoTrade3Text:
        # 	text "That's too bad."

        # 	done

        # 

        # LABEL: _WrongMon3Text:
        # 	text "...This is no"

        # 	line "@"

        # 	text_ram wInGameTradeGiveMonName

        # 	text "."

        # 

        # 	para "If you get one,"

        # 	line "trade it with me!"

        # 	done

        # 

        # LABEL: _Thanks3Text:
        # 	text "Thanks pal!"

        # 	done

        # 

        # LABEL: _AfterTrade3Text:
        # 	text "How is my old"

        # 	line "@"

        # 	text_ram wInGameTradeReceiveMonName

        # 	text "?"

        # 

        # 	para "My @"

        # 	text_ram wInGameTradeGiveMonName

        # 	text " is"

        # 	line "doing great!"

        # 	done

        # 

        # LABEL: _NothingToCutText:
        # 	text "There isn't"

        # 	line "anything to CUT!"

        # 	prompt

        # 

        # LABEL: _UsedCutText:
        # 	text_ram wNameBuffer

        # 	text " hacked"

        # 	line "away with CUT!"

        # 	prompt


