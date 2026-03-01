class Z80_scripts_Route18Gate2F:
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
        # LABEL: Route18Gate2F_Script
        # Jump to DisableAutoTextBoxDrawing
        # 

        # LABEL: Route18Gate2F_TextPointers
        # 	def_text_pointers

        # 	dw_const Route18Gate2FYoungsterText,       TEXT_ROUTE18GATE2F_YOUNGSTER

        # 	dw_const Route18Gate2FLeftBinocularsText,  TEXT_ROUTE18GATE2F_LEFT_BINOCULARS

        # 	dw_const Route18Gate2FRightBinocularsText, TEXT_ROUTE18GATE2F_RIGHT_BINOCULARS

        # 

        # LABEL: Route18Gate2FYoungsterText
        # 	text_asm

        self.A = TRADE_FOR_MARC
        # 	ld [wWhichTrade], a

        # 	predef DoInGameTradeDialogue

        # Jump to TextScriptEnd
        # 

        # LABEL: Route18Gate2FLeftBinocularsText
        # 	text_asm

        self.HL = .Text
        # Jump to GateUpstairsScript_PrintIfFacingUp
        # 

        # LABEL: .Text
        # 	text_far _Route18Gate2FLeftBinocularsText

        # 	text_end

        # 

        # LABEL: Route18Gate2FRightBinocularsText
        # 	text_asm

        self.HL = .Text
        # Jump to GateUpstairsScript_PrintIfFacingUp
        # 

        # LABEL: .Text
        # 	text_far _Route18Gate2FRightBinocularsText

        # 	text_end


