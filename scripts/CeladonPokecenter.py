class Z80_scripts_CeladonPokecenter:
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
        # LABEL: CeladonPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonPokecenterNurseText,            TEXT_CELADONPOKECENTER_NURSE

        # 	dw_const CeladonPokecenterGentlemanText,        TEXT_CELADONPOKECENTER_GENTLEMAN

        # 	dw_const CeladonPokecenterBeautyText,           TEXT_CELADONPOKECENTER_BEAUTY

        # 	dw_const CeladonPokecenterLinkReceptionistText, TEXT_CELADONPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: CeladonPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist

        # 

        # LABEL: CeladonPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: CeladonPokecenterGentlemanText
        # 	text_far _CeladonPokecenterGentlemanText

        # 	text_end

        # 

        # LABEL: CeladonPokecenterBeautyText
        # 	text_far _CeladonPokecenterBeautyText

        # 	text_end


