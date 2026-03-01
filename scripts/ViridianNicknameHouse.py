class Z80_scripts_ViridianNicknameHouse:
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
        # LABEL: ViridianNicknameHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: ViridianNicknameHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const ViridianNicknameHouseBaldingGuyText, TEXT_VIRIDIANNICKNAMEHOUSE_BALDING_GUY

        # 	dw_const ViridianNicknameHouseLittleGirlText, TEXT_VIRIDIANNICKNAMEHOUSE_LITTLE_GIRL

        # 	dw_const ViridianNicknameHouseSpearowText,    TEXT_VIRIDIANNICKNAMEHOUSE_SPEAROW

        # 	dw_const ViridianNicknameHouseSpearySignText, TEXT_VIRIDIANNICKNAMEHOUSE_SPEARY_SIGN

        # 

        # LABEL: ViridianNicknameHouseBaldingGuyText
        # 	text_far _ViridianNicknameHouseBaldingGuyText

        # 	text_end

        # 

        # LABEL: ViridianNicknameHouseLittleGirlText
        # 	text_far _ViridianNicknameHouseLittleGirlText

        # 	text_end

        # 

        # LABEL: ViridianNicknameHouseSpearowText
        # 	text_asm

        self.HL = .Text
        # self.PrintText()
        self.A = SPEAROW
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: .Text
        # 	text_far _ViridianNicknameHouseSpearowText

        # 	text_end

        # 

        # LABEL: ViridianNicknameHouseSpearySignText
        # 	text_far _ViridianNicknameHouseSpearySignText

        # 	text_end


