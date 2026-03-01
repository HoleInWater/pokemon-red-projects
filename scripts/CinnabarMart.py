class Z80_scripts_CinnabarMart:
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
        # LABEL: CinnabarMart_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CinnabarMart_TextPointers
        # 	def_text_pointers

        # 	dw_const CinnabarMartClerkText,        TEXT_CINNABARMART_CLERK

        # 	dw_const CinnabarMartSilphWorkerFText, TEXT_CINNABARMART_SILPH_WORKER_F

        # 	dw_const CinnabarMartScientistText,    TEXT_CINNABARMART_SCIENTIST

        # 

        # LABEL: CinnabarMartSilphWorkerFText
        # 	text_far _CinnabarMartSilphWorkerFText

        # 	text_end

        # 

        # LABEL: CinnabarMartScientistText
        # 	text_far _CinnabarMartScientistText

        # 	text_end


