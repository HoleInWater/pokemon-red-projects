class Z80_scripts_VermilionTradeHouse:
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
        # LABEL: VermilionTradeHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: VermilionTradeHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const VermilionTradeHouseLittleGirlText, TEXT_VERMILIONTRADEHOUSE_LITTLE_GIRL

        # 

        # LABEL: VermilionTradeHouseLittleGirlText
        # 	text_asm

        self.A = TRADE_FOR_DUX
        # 	ld [wWhichTrade], a

        # 	predef DoInGameTradeDialogue

        # Jump to TextScriptEnd

