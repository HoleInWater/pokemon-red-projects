class Z80_scripts_SaffronMart:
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
        # LABEL: SaffronMart_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SaffronMart_TextPointers
        # 	def_text_pointers

        # 	dw_const SaffronMartClerkText,        TEXT_SAFFRONMART_CLERK

        # 	dw_const SaffronMartSuperNerdText,    TEXT_SAFFRONMART_SUPER_NERD

        # 	dw_const SaffronMartCooltrainerFText, TEXT_SAFFRONMART_COOLTRAINER_F

        # 

        # LABEL: SaffronMartSuperNerdText
        # 	text_far _SaffronMartSuperNerdText

        # 	text_end

        # 

        # LABEL: SaffronMartCooltrainerFText
        # 	text_far _SaffronMartCooltrainerFText

        # 	text_end


