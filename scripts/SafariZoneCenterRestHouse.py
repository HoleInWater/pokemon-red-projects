class Z80_scripts_SafariZoneCenterRestHouse:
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
        # LABEL: SafariZoneCenterRestHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SafariZoneCenterRestHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const SafariZoneCenterRestHouseGirlText,      TEXT_SAFARIZONECENTERRESTHOUSE_GIRL

        # 	dw_const SafariZoneCenterRestHouseScientistText, TEXT_SAFARIZONECENTERRESTHOUSE_SCIENTIST

        # 

        # LABEL: SafariZoneCenterRestHouseGirlText
        # 	text_far _SafariZoneCenterRestHouseGirlText

        # 	text_end

        # 

        # LABEL: SafariZoneCenterRestHouseScientistText
        # 	text_far _SafariZoneCenterRestHouseScientistText

        # 	text_end


