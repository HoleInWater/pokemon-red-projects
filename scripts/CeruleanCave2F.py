class Z80_scripts_CeruleanCave2F:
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
        # LABEL: CeruleanCave2F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeruleanCave2F_TextPointers
        # 	def_text_pointers

        # 	dw_const PickUpItemText, TEXT_CERULEANCAVE2F_PP_UP

        # 	dw_const PickUpItemText, TEXT_CERULEANCAVE2F_ULTRA_BALL

        # 	dw_const PickUpItemText, TEXT_CERULEANCAVE2F_FULL_RESTORE


