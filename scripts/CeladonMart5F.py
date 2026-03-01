class Z80_scripts_CeladonMart5F:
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
        # LABEL: CeladonMart5F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonMart5F_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonMart5FGentlemanText,        TEXT_CELADONMART5F_GENTLEMAN

        # 	dw_const CeladonMart5FSailorText,           TEXT_CELADONMART5F_SAILOR

        # 	dw_const CeladonMart5FClerk1Text,           TEXT_CELADONMART5F_CLERK1

        # 	dw_const CeladonMart5FClerk2Text,           TEXT_CELADONMART5F_CLERK2

        # 	dw_const CeladonMart5FCurrentFloorSignText, TEXT_CELADONMART5F_CURRENT_FLOOR_SIGN

        # 

        # LABEL: CeladonMart5FGentlemanText
        # 	text_far _CeladonMart5FGentlemanText

        # 	text_end

        # 

        # LABEL: CeladonMart5FSailorText
        # 	text_far _CeladonMart5FSailorText

        # 	text_end

        # 

        # LABEL: CeladonMart5FCurrentFloorSignText
        # 	text_far _CeladonMart5FCurrentFloorSignText

        # 	text_end


