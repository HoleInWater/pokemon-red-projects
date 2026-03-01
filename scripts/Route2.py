class Z80_scripts_Route2:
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
        # LABEL: Route2_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: Route2_TextPointers
        # 	def_text_pointers

        # 	dw_const PickUpItemText,             TEXT_ROUTE2_MOON_STONE

        # 	dw_const PickUpItemText,             TEXT_ROUTE2_HP_UP

        # 	dw_const Route2SignText,             TEXT_ROUTE2_SIGN

        # 	dw_const Route2DiglettsCaveSignText, TEXT_ROUTE2_DIGLETTS_CAVE_SIGN

        # 

        # LABEL: Route2SignText
        # 	text_far _Route2SignText

        # 	text_end

        # 

        # LABEL: Route2DiglettsCaveSignText
        # 	text_far _Route2DiglettsCaveSignText

        # 	text_end


