class Z80_scripts_ViridianSchoolHouse:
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
        # LABEL: ViridianSchoolHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: ViridianSchoolHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const ViridianSchoolHouseBrunetteGirlText, TEXT_VIRIDIANSCHOOLHOUSE_BRUNETTE_GIRL

        # 	dw_const ViridianSchoolHouseCooltrainerFText, TEXT_VIRIDIANSCHOOLHOUSE_COOLTRAINER_F

        # 

        # LABEL: ViridianSchoolHouseBrunetteGirlText
        # 	text_far _ViridianSchoolHouseBrunetteGirlText

        # 	text_end

        # 

        # LABEL: ViridianSchoolHouseCooltrainerFText
        # 	text_far _ViridianSchoolHouseCooltrainerFText

        # 	text_end


