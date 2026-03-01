class Z80_scripts_CeruleanTradeHouse:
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
        # LABEL: CeruleanTradeHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeruleanTradeHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const CeruleanTradeHouseGrannyText,  TEXT_CERULEANTRADEHOUSE_GRANNY

        # 	dw_const CeruleanTradeHouseGamblerText, TEXT_CERULEANTRADEHOUSE_GAMBLER

        # 

        # LABEL: CeruleanTradeHouseGrannyText
        # 	text_far _CeruleanTradeHouseGrannyText

        # 	text_end

        # 

        # LABEL: CeruleanTradeHouseGamblerText
        # 	text_asm

        self.A = TRADE_FOR_LOLA
        # 	ld [wWhichTrade], a

        # 	predef DoInGameTradeDialogue

        # Jump to TextScriptEnd

