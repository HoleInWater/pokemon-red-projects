class Z80_scripts_Route2TradeHouse:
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
        # LABEL: Route2TradeHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: Route2TradeHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const Route2TradeHouseScientistText,  TEXT_ROUTE2TRADEHOUSE_SCIENTIST

        # 	dw_const Route2TradeHouseGameboyKidText, TEXT_ROUTE2TRADEHOUSE_GAMEBOY_KID

        # 

        # LABEL: Route2TradeHouseScientistText
        # 	text_far _Route2TradeHouseScientistText

        # 	text_end

        # 

        # LABEL: Route2TradeHouseGameboyKidText
        # 	text_asm

        self.A = TRADE_FOR_MARCEL
        # 	ld [wWhichTrade], a

        # 	predef DoInGameTradeDialogue

        # Jump to TextScriptEnd

