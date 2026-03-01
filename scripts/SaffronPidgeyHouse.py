class Z80_scripts_SaffronPidgeyHouse:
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
        # LABEL: SaffronPidgeyHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SaffronPidgeyHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const SaffronPidgeyHouseBrunetteGirlText, TEXT_SAFFRONPIDGEYHOUSE_BRUNETTE_GIRL

        # 	dw_const SaffronPidgeyHousePidgeyText,       TEXT_SAFFRONPIDGEYHOUSE_PIDGEY

        # 	dw_const SaffronPidgeyHouseYoungsterText,    TEXT_SAFFRONPIDGEYHOUSE_YOUNGSTER

        # 	dw_const SaffronPidgeyHousePaperText,        TEXT_SAFFRONPIDGEYHOUSE_PAPER

        # 

        # LABEL: SaffronPidgeyHouseBrunetteGirlText
        # 	text_far _SaffronPidgeyHouseBrunetteGirlText

        # 	text_end

        # 

        # LABEL: SaffronPidgeyHousePidgeyText
        # 	text_far _SaffronPidgeyHousePidgeyText

        # 	text_asm

        self.A = PIDGEY
        # self.PlayCry()
        # Jump to TextScriptEnd
        # 

        # LABEL: SaffronPidgeyHouseYoungsterText
        # 	text_far _SaffronPidgeyHouseYoungsterText

        # 	text_end

        # 

        # LABEL: SaffronPidgeyHousePaperText
        # 	text_far _SaffronPidgeyHousePaperText

        # 	text_end


