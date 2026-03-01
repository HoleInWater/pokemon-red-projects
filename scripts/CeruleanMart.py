class Z80_scripts_CeruleanMart:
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
        # LABEL: CeruleanMart_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeruleanMart_TextPointers
        # 	def_text_pointers

        # 	dw_const CeruleanMartClerkText,        TEXT_CERULEANMART_CLERK

        # 	dw_const CeruleanMartCooltrainerMText, TEXT_CERULEANMART_COOLTRAINER_M

        # 	dw_const CeruleanMartCooltrainerFText, TEXT_CERULEANMART_COOLTRAINER_F

        # 

        # LABEL: CeruleanMartCooltrainerMText
        # 	text_far _CeruleanMartCooltrainerMText

        # 	text_end

        # 

        # LABEL: CeruleanMartCooltrainerFText
        # 	text_far _CeruleanMartCooltrainerFText

        # 	text_end


