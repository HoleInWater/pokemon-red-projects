class Z80_scripts_FuchsiaMart:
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
        # LABEL: FuchsiaMart_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: FuchsiaMart_TextPointers
        # 	def_text_pointers

        # 	dw_const FuchsiaMartClerkText,         TEXT_FUCHSIAMART_CLERK

        # 	dw_const FuchsiaMartMiddleAgedManText, TEXT_FUCHSIAMART_MIDDLE_AGED_MAN

        # 	dw_const FuchsiaMartCooltrainerFText,  TEXT_FUCHSIAMART_COOLTRAINER_F

        # 

        # LABEL: FuchsiaMartMiddleAgedManText
        # 	text_far _FuchsiaMartMiddleAgedManText

        # 	text_end

        # 

        # LABEL: FuchsiaMartCooltrainerFText
        # 	text_far _FuchsiaMartCooltrainerFText

        # 	text_end


