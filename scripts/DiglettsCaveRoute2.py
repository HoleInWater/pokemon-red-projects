class Z80_scripts_DiglettsCaveRoute2:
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
        # LABEL: DiglettsCaveRoute2_Script
        self.A = ROUTE_2
        # 	ld [wLastMap], a

        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: DiglettsCaveRoute2_TextPointers
        # 	def_text_pointers

        # 	dw_const DiglettsCaveRoute2FishingGuruText, TEXT_DIGLETTSCAVEROUTE2_FISHING_GURU

        # 

        # LABEL: DiglettsCaveRoute2FishingGuruText
        # 	text_far _DiglettsCaveRoute2FishingGuruText

        # 	text_end


