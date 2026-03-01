class Z80_scripts_SafariZoneEast:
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
        # LABEL: SafariZoneEast_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SafariZoneEast_TextPointers
        # 	def_text_pointers

        # 	dw_const PickUpItemText,                  TEXT_SAFARIZONEEAST_FULL_RESTORE

        # 	dw_const PickUpItemText,                  TEXT_SAFARIZONEEAST_MAX_RESTORE

        # 	dw_const PickUpItemText,                  TEXT_SAFARIZONEEAST_CARBOS

        # 	dw_const PickUpItemText,                  TEXT_SAFARIZONEEAST_TM_EGG_BOMB

        # 	dw_const SafariZoneEastRestHouseSignText, TEXT_SAFARIZONEEAST_REST_HOUSE_SIGN

        # 	dw_const SafariZoneEastTrainerTipsText,   TEXT_SAFARIZONEEAST_TRAINER_TIPS

        # 	dw_const SafariZoneEastSignText,          TEXT_SAFARIZONEEAST_SIGN

        # 

        # LABEL: SafariZoneEastRestHouseSignText
        # 	text_far _SafariZoneEastRestHouseSignText

        # 	text_end

        # 

        # LABEL: SafariZoneEastTrainerTipsText
        # 	text_far _SafariZoneEastTrainerTipsText

        # 	text_end

        # 

        # LABEL: SafariZoneEastSignText
        # 	text_far _SafariZoneEastSignText

        # 	text_end


