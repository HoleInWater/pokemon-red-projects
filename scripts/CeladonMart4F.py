class Z80_scripts_CeladonMart4F:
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
        # LABEL: CeladonMart4F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonMart4F_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonMart4FClerkText,            TEXT_CELADONMART4F_CLERK

        # 	dw_const CeladonMart4FSuperNerdText,        TEXT_CELADONMART4F_SUPER_NERD

        # 	dw_const CeladonMart4FYoungsterText,        TEXT_CELADONMART4F_YOUNGSTER

        # 	dw_const CeladonMart4FCurrentFloorSignText, TEXT_CELADONMART4F_CURRENT_FLOOR_SIGN

        # 

        # LABEL: CeladonMart4FSuperNerdText
        # 	text_far _CeladonMart4FSuperNerdText

        # 	text_end

        # 

        # LABEL: CeladonMart4FYoungsterText
        # 	text_far _CeladonMart4FYoungsterText

        # 	text_end

        # 

        # LABEL: CeladonMart4FCurrentFloorSignText
        # 	text_far _CeladonMart4FCurrentFloorSignText

        # 	text_end


