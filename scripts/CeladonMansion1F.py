class Z80_scripts_CeladonMansion1F:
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
        # LABEL: CeladonMansion1F_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonMansion1F_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonMansion1FMeowthText,            TEXT_CELADONMANSION1F_MEOWTH

        # 	dw_const CeladonMansion1FGrannyText,            TEXT_CELADONMANSION1F_GRANNY

        # 	dw_const CeladonMansion1FClefairyText,          TEXT_CELADONMANSION1F_CLEFAIRY

        # 	dw_const CeladonMansion1FNidoranFText,          TEXT_CELADONMANSION1F_NIDORANF

        # 	dw_const CeladonMansion1FManagersSuiteSignText, TEXT_CELADONMANSION1F_MANAGERS_SUITE_SIGN

        # 

        # LABEL: CeladonMansion1_PlayCryScript
        # self.PlayCry()
        # Jump to TextScriptEnd
        # 

        # LABEL: CeladonMansion1FMeowthText
        # 	text_far _CeladonMansion1FMeowthText

        # 	text_asm

        self.A = 0xMEOWT
        # Jump to CeladonMansion1_PlayCryScript
        # 

        # LABEL: CeladonMansion1FGrannyText
        # 	text_far _CeladonMansion1FGrannyText

        # 	text_end

        # 

        # LABEL: CeladonMansion1FClefairyText
        # 	text_far _CeladonMansion1FClefairyText

        # 	text_asm

        self.A = CLEFAIRY
        # Jump to CeladonMansion1_PlayCryScript
        # 

        # LABEL: CeladonMansion1FNidoranFText
        # 	text_far _CeladonMansion1FNidoranFText

        # 	text_asm

        self.A = NIDORAN_F
        # Jump to CeladonMansion1_PlayCryScript
        # 

        # LABEL: CeladonMansion1FManagersSuiteSignText
        # 	text_far _CeladonMansion1FManagersSuiteSignText

        # 	text_end


