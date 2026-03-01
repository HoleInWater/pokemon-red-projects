class Z80_scripts_UndergroundPathRoute5:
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
        # LABEL: UndergroundPathRoute5_Script
        self.A = ROUTE_5
        # 	ld [wLastMap], a

        return
        # 

        # LABEL: UndergroundPathEntranceRoute5_TextScriptEndingText
        # 	text_end

        # 

        # LABEL: UndergroundPathRoute5_TextPointers
        # 	def_text_pointers

        # 	dw_const UndergroundPathRoute5LittleGirlText, TEXT_UNDERGROUNDPATHROUTE5_LITTLE_GIRL

        # 

        # LABEL: UndergroundPathRoute5LittleGirlText
        # 	text_asm

        self.A = TRADE_FOR_SPOT
        # 	ld [wWhichTrade], a

        # 	predef DoInGameTradeDialogue

        self.HL = UndergroundPathEntranceRoute5_TextScriptEndingText
        return

