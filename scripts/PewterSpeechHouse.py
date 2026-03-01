class Z80_scripts_PewterSpeechHouse:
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
        # LABEL: PewterSpeechHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: PewterSpeechHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const PewterSpeechHouseGamblerText,   TEXT_PEWTERSPEECHHOUSE_GAMBLER

        # 	dw_const PewterSpeechHouseYoungsterText, TEXT_PEWTERSPEECHHOUSE_YOUNGSTER

        # 

        # LABEL: PewterSpeechHouseGamblerText
        # 	text_far _PewterSpeechHouseGamblerText

        # 	text_end

        # 

        # LABEL: PewterSpeechHouseYoungsterText
        # 	text_far _PewterSpeechHouseYoungsterText

        # 	text_end


