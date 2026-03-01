class Z80_scripts_CeruleanPokecenter:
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
        # LABEL: CeruleanPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeruleanPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const CeruleanPokecenterNurseText,            TEXT_CERULEANPOKECENTER_NURSE

        # 	dw_const CeruleanPokecenterSuperNerdText,        TEXT_CERULEANPOKECENTER_SUPER_NERD

        # 	dw_const CeruleanPokecenterGentlemanText,        TEXT_CERULEANPOKECENTER_GENTLEMAN

        # 	dw_const CeruleanPokecenterLinkReceptionistText, TEXT_CERULEANPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: CeruleanPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist

        # 

        # LABEL: CeruleanPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: CeruleanPokecenterSuperNerdText
        # 	text_far _CeruleanPokecenterSuperNerdText

        # 	text_end

        # 

        # LABEL: CeruleanPokecenterGentlemanText
        # 	text_far _CeruleanPokecenterGentlemanText

        # 	text_end


