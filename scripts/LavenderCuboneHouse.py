class Z80_scripts_LavenderCuboneHouse:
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
        # LABEL: LavenderCuboneHouse_Script
        # self.EnableAutoTextBoxDrawing()
        return
        # 

        # LABEL: LavenderCuboneHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const LavenderCuboneHouseCuboneText,       TEXT_LAVENDERCUBONEHOUSE_CUBONE

        # 	dw_const LavenderCuboneHouseBrunetteGirlText, TEXT_LAVENDERCUBONEHOUSE_BRUNETTE_GIRL

        # 

        # LABEL: LavenderCuboneHouseCuboneText
        # 	text_far _LavenderCuboneHouseCuboneText

        # 	text_asm

        self.A = CUBONE
        # self.PlayCry()
        # Jump to TextScriptEnd
        # 

        # LABEL: LavenderCuboneHouseBrunetteGirlText
        # 	text_asm

        # 	CheckEvent EVENT_RESCUED_MR_FUJI

        # Jump to nz, .rescued_mr_fuji
        self.HL = .PoorCubonesMotherText
        # self.PrintText()
        # Jump to .done
        # .rescued_mr_fuji

        self.HL = .TheGhostIsGoneText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .PoorCubonesMotherText
        # 	text_far _LavenderCuboneHouseBrunetteGirlPoorCubonesMotherText

        # 	text_end

        # 

        # LABEL: .TheGhostIsGoneText
        # 	text_far _LavenderCuboneHouseBrunetteGirlGhostIsGoneText

        # 	text_end


