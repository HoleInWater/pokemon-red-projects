class Z80_scripts_CinnabarLabTradeRoom:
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
        # LABEL: CinnabarLabTradeRoom_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CinnabarLabTradeRoom_TextPointers
        # 	def_text_pointers

        # 	dw_const CinnabarLabTradeRoomSuperNerdText, TEXT_CINNABARLABTRADEROOM_SUPER_NERD

        # 	dw_const CinnabarLabTradeRoomGrampsText,    TEXT_CINNABARLABTRADEROOM_GRAMPS

        # 	dw_const CinnabarLabTradeRoomBeautyText,    TEXT_CINNABARLABTRADEROOM_BEAUTY

        # 

        # LABEL: CinnabarLabTradeRoomSuperNerdText
        # 	text_far _CinnabarLabTradeRoomSuperNerdText

        # 	text_end

        # 

        # LABEL: CinnabarLabTradeRoomGrampsText
        # 	text_asm

        self.A = TRADE_FOR_DORIS
        # 	ld [wWhichTrade], a

        # Jump to CinnabarLabTradeRoomDoTrade
        # 

        # LABEL: CinnabarLabTradeRoomBeautyText
        # 	text_asm

        self.A = TRADE_FOR_CRINKLES
        # 	ld [wWhichTrade], a

        # LABEL: CinnabarLabTradeRoomDoTrade
        # 	predef DoInGameTradeDialogue

        # Jump to TextScriptEnd

