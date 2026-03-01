class Z80_scripts_UndergroundPathRoute7:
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
        # LABEL: UndergroundPathRoute7_Script
        self.A = ROUTE_7
        # 	ld [wLastMap], a

        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: UndergroundPathRoute7_TextPointers
        # 	def_text_pointers

        # 	dw_const UndergroundPathRoute7MiddleAgedManText, TEXT_UNDERGROUNDPATHROUTE7_MIDDLE_AGED_MAN

        # 

        # LABEL: UndergroundPathRoute7MiddleAgedManText
        # 	text_far _UndergroundPathRoute7MiddleAgedManText

        # 	text_end


