class Z80_scripts_DiglettsCaveRoute11:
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
        # LABEL: DiglettsCaveRoute11_Script
        # self.EnableAutoTextBoxDrawing()
        self.A = ROUTE_11
        # 	ld [wLastMap], a

        return
        # 

        # LABEL: DiglettsCaveRoute11_TextPointers
        # 	def_text_pointers

        # 	dw_const DiglettsCaveRoute11GamblerText, TEXT_DIGLETTSCAVEROUTE11_GAMBLER

        # 

        # LABEL: DiglettsCaveRoute11GamblerText
        # 	text_far _DiglettsCaveRoute11GamblerText

        # 	text_end


