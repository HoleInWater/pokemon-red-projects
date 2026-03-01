class Z80_scripts_VermilionMart:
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
        # LABEL: VermilionMart_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: VermilionMart_TextPointers
        # 	def_text_pointers

        # 	dw_const VermilionMartClerkText,        TEXT_VERMILIONMART_CLERK

        # 	dw_const VermilionMartCooltrainerMText, TEXT_VERMILIONMART_COOLTRAINER_M

        # 	dw_const VermilionMartCooltrainerFText, TEXT_VERMILIONMART_COOLTRAINER_F

        # 

        # LABEL: VermilionMartCooltrainerMText
        # 	text_far _VermilionMartCooltrainerMText

        # 	text_end

        # 

        # LABEL: VermilionMartCooltrainerFText
        # 	text_far _VermilionMartCooltrainerFText

        # 	text_end


