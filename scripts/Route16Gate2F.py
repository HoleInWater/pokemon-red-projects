class Z80_scripts_Route16Gate2F:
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
        # LABEL: Route16Gate2F_Script
        # Jump to DisableAutoTextBoxDrawing
        # 

        # LABEL: Route16Gate2F_TextPointers
        # 	def_text_pointers

        # 	dw_const Route16Gate2FLittleBoyText,       TEXT_ROUTE16GATE2F_LITTLE_BOY

        # 	dw_const Route16Gate2FLittleGirlText,      TEXT_ROUTE16GATE2F_LITTLE_GIRL

        # 	dw_const Route16Gate2FLeftBinocularsText,  TEXT_ROUTE16GATE2F_LEFT_BINOCULARS

        # 	dw_const Route16Gate2FRightBinocularsText, TEXT_ROUTE16GATE2F_RIGHT_BINOCULARS

        # 

        # LABEL: Route16Gate2FLittleBoyText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _Route16Gate2FLittleBoyText

        # 	text_end

        # 

        # LABEL: Route16Gate2FLittleGirlText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _Route16Gate2FLittleGirlText

        # 	text_end

        # 

        # LABEL: Route16Gate2FLeftBinocularsText
        # 	text_asm

        self.HL = .Text
        # Jump to GateUpstairsScript_PrintIfFacingUp
        # 

        # LABEL: .Text
        # 	text_far _Route16Gate2FLeftBinocularsText

        # 	text_end

        # 

        # LABEL: Route16Gate2FRightBinocularsText
        # 	text_asm

        self.HL = .Text
        # Jump to GateUpstairsScript_PrintIfFacingUp
        # 

        # LABEL: .Text
        # 	text_far _Route16Gate2FRightBinocularsText

        # 	text_end


