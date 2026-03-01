class Z80_scripts_Route5:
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
        # LABEL: Route5_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: Route5_TextPointers
        # 	def_text_pointers

        # 	dw_const Route5UndergroundPathSignText, TEXT_ROUTE5_UNDERGROUND_PATH_SIGN

        # 

        # LABEL: Route5UndergroundPathSignText
        # 	text_far _Route5UndergroundPathSignText

        # 	text_end


