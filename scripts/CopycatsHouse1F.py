class Z80_scripts_CopycatsHouse1F:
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
        # LABEL: CopycatsHouse1F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CopycatsHouse1F_TextPointers
        # 	def_text_pointers

        # 	dw_const CopycatsHouse1FMiddleAgedWomanText, TEXT_COPYCATSHOUSE1F_MIDDLE_AGED_WOMAN

        # 	dw_const CopycatsHouse1FMiddleAgedManText,   TEXT_COPYCATSHOUSE1F_MIDDLE_AGED_MAN

        # 	dw_const CopycatsHouse1FChanseyText,         TEXT_COPYCATSHOUSE1F_CHANSEY

        # 

        # LABEL: CopycatsHouse1FMiddleAgedWomanText
        # 	text_far _CopycatsHouse1FMiddleAgedWomanText

        # 	text_end

        # 

        # LABEL: CopycatsHouse1FMiddleAgedManText
        # 	text_far _CopycatsHouse1FMiddleAgedManText

        # 	text_end

        # 

        # LABEL: CopycatsHouse1FChanseyText
        # 	text_far _CopycatsHouse1FChanseyText

        # 	text_asm

        self.A = CHANSEY
        # self.PlayCry()
        # Jump to TextScriptEnd

