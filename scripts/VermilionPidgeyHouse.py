class Z80_scripts_VermilionPidgeyHouse:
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
        # LABEL: VermilionPidgeyHouse_Script
        # self.EnableAutoTextBoxDrawing()
        return
        # 

        # LABEL: VermilionPidgeyHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const VermilionPidgeyHouseYoungsterText, TEXT_VERMILIONPIDGEYHOUSE_YOUNGSTER

        # 	dw_const VermilionPidgeyHousePidgeyText,    TEXT_VERMILIONPIDGEYHOUSE_PIDGEY

        # 	dw_const VermilionPidgeyHouseLetterText,    TEXT_VERMILIONPIDGEYHOUSE_LETTER

        # 

        # LABEL: VermilionPidgeyHouseYoungsterText
        # 	text_far _VermilionPidgeyHouseYoungsterText

        # 	text_end

        # 

        # LABEL: VermilionPidgeyHousePidgeyText
        # 	text_far _VermilionPidgeyHousePidgeyText

        # 	text_asm

        self.A = PIDGEY
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: VermilionPidgeyHouseLetterText
        # 	text_far _VermilionPidgeyHouseLetterText

        # 	text_end


