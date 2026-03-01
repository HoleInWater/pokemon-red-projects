class Z80_scripts_Route15Gate1F:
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
        # LABEL: Route15Gate1F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: Route15Gate1F_TextPointers
        # 	def_text_pointers

        # 	dw_const Route15Gate1FGuardText, TEXT_ROUTE15GATE1F_GUARD

        # 

        # LABEL: Route15Gate1FGuardText
        # 	text_far _Route15Gate1FGuardText

        # 	text_end


