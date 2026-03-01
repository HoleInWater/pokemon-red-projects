class Z80_scripts_SafariZoneNorth:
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
        # LABEL: SafariZoneNorth_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SafariZoneNorth_TextPointers
        # 	def_text_pointers

        # 	dw_const PickUpItemText,                   TEXT_SAFARIZONENORTH_PROTEIN

        # 	dw_const PickUpItemText,                   TEXT_SAFARIZONENORTH_TM_SKULL_BASH

        # 	dw_const SafariZoneNorthRestHouseSignText, TEXT_SAFARIZONENORTH_REST_HOUSE_SIGN

        # 	dw_const SafariZoneNorthTrainerTips1Text,  TEXT_SAFARIZONENORTH_TRAINER_TIPS_1

        # 	dw_const SafariZoneNorthSignText,          TEXT_SAFARIZONENORTH_SIGN

        # 	dw_const SafariZoneNorthTrainerTips2Text,  TEXT_SAFARIZONENORTH_TRAINER_TIPS_2

        # 	dw_const SafariZoneNorthTrainerTips3Text,  TEXT_SAFARIZONENORTH_TRAINER_TIPS_3

        # 

        # LABEL: SafariZoneNorthRestHouseSignText
        # 	text_far _SafariZoneNorthRestHouseSignText

        # 	text_end

        # 

        # LABEL: SafariZoneNorthTrainerTips1Text
        # 	text_far _SafariZoneNorthTrainerTips1Text

        # 	text_end

        # 

        # LABEL: SafariZoneNorthSignText
        # 	text_far _SafariZoneNorthSignText

        # 	text_end

        # 

        # LABEL: SafariZoneNorthTrainerTips2Text
        # 	text_far _SafariZoneNorthTrainerTips2Text

        # 	text_end

        # 

        # LABEL: SafariZoneNorthTrainerTips3Text
        # 	text_far _SafariZoneNorthTrainerTips3Text

        # 	text_end


