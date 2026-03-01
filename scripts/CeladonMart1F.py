class Z80_scripts_CeladonMart1F:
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
        # LABEL: CeladonMart1F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonMart1F_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonMart1FReceptionistText,     TEXT_CELADONMART1F_RECEPTIONIST

        # 	dw_const CeladonMart1FDirectorySignText,    TEXT_CELADONMART1F_DIRECTORY_SIGN

        # 	dw_const CeladonMart1FCurrentFloorSignText, TEXT_CELADONMART1F_CURRENT_FLOOR_SIGN

        # 

        # LABEL: CeladonMart1FReceptionistText
        # 	text_far _CeladonMart1FReceptionistText

        # 	text_end

        # 

        # LABEL: CeladonMart1FDirectorySignText
        # 	text_far _CeladonMart1FDirectorySignText

        # 	text_end

        # 

        # LABEL: CeladonMart1FCurrentFloorSignText
        # 	text_far _CeladonMart1FCurrentFloorSignText

        # 	text_end


