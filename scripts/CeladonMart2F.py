class Z80_scripts_CeladonMart2F:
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
        # LABEL: CeladonMart2F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonMart2F_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonMart2FClerk1Text,           TEXT_CELADONMART2F_CLERK1

        # 	dw_const CeladonMart2FClerk2Text,           TEXT_CELADONMART2F_CLERK2

        # 	dw_const CeladonMart2FMiddleAgedManText,    TEXT_CELADONMART2F_MIDDLE_AGED_MAN

        # 	dw_const CeladonMart2FGirlText,             TEXT_CELADONMART2F_GIRL

        # 	dw_const CeladonMart2FCurrentFloorSignText, TEXT_CELADONMART2F_CURRENT_FLOOR_SIGN

        # 

        # LABEL: CeladonMart2FMiddleAgedManText
        # 	text_far _CeladonMart2FMiddleAgedManText

        # 	text_end

        # 

        # LABEL: CeladonMart2FGirlText
        # 	text_far _CeladonMart2FGirlText

        # 	text_end

        # 

        # LABEL: CeladonMart2FCurrentFloorSignText
        # 	text_far _CeladonMart2FCurrentFloorSignText

        # 	text_end


