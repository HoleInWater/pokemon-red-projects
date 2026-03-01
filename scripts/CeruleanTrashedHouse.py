class Z80_scripts_CeruleanTrashedHouse:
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
        # LABEL: CeruleanTrashedHouse_Script
        # self.EnableAutoTextBoxDrawing()
        return
        # 

        # LABEL: CeruleanTrashedHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const CeruleanTrashedHouseFishingGuruText, TEXT_CERULEANTRASHEDHOUSE_FISHING_GURU

        # 	dw_const CeruleanTrashedHouseGirlText,        TEXT_CERULEANTRASHEDHOUSE_GIRL

        # 	dw_const CeruleanTrashedHouseWallHoleText,    TEXT_CERULEANTRASHEDHOUSE_WALL_HOLE

        # 

        # LABEL: CeruleanTrashedHouseFishingGuruText
        # 	text_asm

        self.B = TM_DIG
        # 	predef GetQuantityOfItemInBag

        self.A = self.A & self.B
        # Jump to z, .no_dig_tm
        self.HL = .WhatsLostIsLostText
        # self.PrintText()
        # Jump to .done
        # .no_dig_tm

        self.HL = .TheyStoleATMText
        # self.PrintText()
        # .done

        # Jump to TextScriptEnd
        # 

        # LABEL: .TheyStoleATMText
        # 	text_far _CeruleanTrashedHouseFishingGuruTheyStoleATMText

        # 	text_end

        # 

        # LABEL: .WhatsLostIsLostText
        # 	text_far _CeruleanTrashedHouseFishingGuruWhatsLostIsLostText

        # 	text_end

        # 

        # LABEL: CeruleanTrashedHouseGirlText
        # 	text_far _CeruleanTrashedHouseGirlText

        # 	text_end

        # 

        # LABEL: CeruleanTrashedHouseWallHoleText
        # 	text_far _CeruleanTrashedHouseWallHoleText

        # 	text_end


