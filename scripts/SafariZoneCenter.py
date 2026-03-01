class Z80_scripts_SafariZoneCenter:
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
        # LABEL: SafariZoneCenter_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SafariZoneCenter_TextPointers
        # 	def_text_pointers

        # 	dw_const PickUpItemText,                      TEXT_SAFARIZONECENTER_NUGGET

        # 	dw_const SafariZoneCenterRestHouseSignText,   TEXT_SAFARIZONECENTER_REST_HOUSE_SIGN

        # 	dw_const SafariZoneCenterTrainerTipsSignText, TEXT_SAFARIZONECENTER_TRAINER_TIPS_SIGN

        # 

        # LABEL: SafariZoneCenterRestHouseSignText
        # 	text_far _SafariZoneCenterRestHouseSignText

        # 	text_end

        # 

        # LABEL: SafariZoneCenterTrainerTipsSignText
        # 	text_far _SafariZoneCenterTrainerTipsSignText

        # 	text_end


