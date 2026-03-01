class Z80_scripts_PewterMart:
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
        # LABEL: PewterMart_Script
        # self.EnableAutoTextBoxDrawing()
        self.A = 1 << BIT_NO_AUTO_TEXT_BOX
        # 	ld [wAutoTextBoxDrawingControl], a

        return
        # 

        # LABEL: PewterMart_TextPointers
        # 	def_text_pointers

        # 	dw_const PewterMartClerkText,     TEXT_PEWTERMART_CLERK

        # 	dw_const PewterMartYoungsterText, TEXT_PEWTERMART_YOUNGSTER

        # 	dw_const PewterMartSuperNerdText, TEXT_PEWTERMART_SUPER_NERD

        # 

        # LABEL: PewterMartYoungsterText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _PewterMartYoungsterText

        # 	text_end

        # 

        # LABEL: PewterMartSuperNerdText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _PewterMartSuperNerdText

        # 	text_end


