class Z80_scripts_SafariZoneWest:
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
        # LABEL: SafariZoneWest_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SafariZoneWest_TextPointers
        # 	def_text_pointers

        # 	dw_const PickUpItemText,                         TEXT_SAFARIZONEWEST_MAX_POTION

        # 	dw_const PickUpItemText,                         TEXT_SAFARIZONEWEST_TM_DOUBLE_TEAM

        # 	dw_const PickUpItemText,                         TEXT_SAFARIZONEWEST_MAX_REVIVE

        # 	dw_const PickUpItemText,                         TEXT_SAFARIZONEWEST_GOLD_TEETH

        # 	dw_const SafariZoneWestRestHouseSignText,        TEXT_SAFARIZONEWEST_REST_HOUSE_SIGN

        # 	dw_const SafariZoneWestFindWardensTeethSignText, TEXT_SAFARIZONEWEST_FIND_WARDENS_TEETH_SIGN

        # 	dw_const SafariZoneWestTrainerTipsText,          TEXT_SAFARIZONEWEST_TRAINER_TIPS

        # 	dw_const SafariZoneWestSignText,                 TEXT_SAFARIZONEWEST_SIGN

        # 

        # LABEL: SafariZoneWestRestHouseSignText
        # 	text_far _SafariZoneWestRestHouseSignText

        # 	text_end

        # 

        # LABEL: SafariZoneWestFindWardensTeethSignText
        # 	text_far _SafariZoneWestFindWardensTeethSignText

        # 	text_end

        # 

        # LABEL: SafariZoneWestTrainerTipsText
        # 	text_far _SafariZoneWestTrainerTipsText

        # 	text_end

        # 

        # LABEL: SafariZoneWestSignText
        # 	text_far _SafariZoneWestSignText

        # 	text_end


