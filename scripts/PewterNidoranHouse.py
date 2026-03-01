class Z80_scripts_PewterNidoranHouse:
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
        # LABEL: PewterNidoranHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: PewterNidoranHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const PewterNidoranHouseNidoranText,       TEXT_PEWTERNIDORANHOUSE_NIDORAN

        # 	dw_const PewterNidoranHouseLittleBoyText,     TEXT_PEWTERNIDORANHOUSE_LITTLE_BOY

        # 	dw_const PewterNidoranHouseMiddleAgedManText, TEXT_PEWTERNIDORANHOUSE_MIDDLE_AGED_MAN

        # 

        # LABEL: PewterNidoranHouseNidoranText
        # 	text_far _PewterNidoranHouseNidoranText

        # 	text_asm

        self.A = NIDORAN_M
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd
        # 

        # LABEL: PewterNidoranHouseLittleBoyText
        # 	text_far _PewterNidoranHouseLittleBoyText

        # 	text_end

        # 

        # LABEL: PewterNidoranHouseMiddleAgedManText
        # 	text_far _PewterNidoranHouseMiddleAgedManText

        # 	text_end


