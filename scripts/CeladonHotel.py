class Z80_scripts_CeladonHotel:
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
        # LABEL: CeladonHotel_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonHotel_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonHotelGrannyText,    TEXT_CELADONHOTEL_GRANNY

        # 	dw_const CeladonHotelBeautyText,    TEXT_CELADONHOTEL_BEAUTY

        # 	dw_const CeladonHotelSuperNerdText, TEXT_CELADONHOTEL_SUPER_NERD

        # 

        # LABEL: CeladonHotelGrannyText
        # 	text_far _CeladonHotelGrannyText

        # 	text_end

        # 

        # LABEL: CeladonHotelBeautyText
        # 	text_far _CeladonHotelBeautyText

        # 	text_end

        # 

        # LABEL: CeladonHotelSuperNerdText
        # 	text_far _CeladonHotelSuperNerdText

        # 	text_end


