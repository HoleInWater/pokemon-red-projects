class Z80_scripts_CinnabarPokecenter:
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
        # LABEL: CinnabarPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CinnabarPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const CinnabarPokecenterNurseText,            TEXT_CINNABARPOKECENTER_NURSE

        # 	dw_const CinnabarPokecenterCooltrainerFText,     TEXT_CINNABARPOKECENTER_COOLTRAINER_F

        # 	dw_const CinnabarPokecenterGentlemanText,        TEXT_CINNABARPOKECENTER_GENTLEMAN

        # 	dw_const CinnabarPokecenterLinkReceptionistText, TEXT_CINNABARPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: CinnabarPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: CinnabarPokecenterCooltrainerFText
        # 	text_far _CinnabarPokecenterCooltrainerFText

        # 	text_end

        # 

        # LABEL: CinnabarPokecenterGentlemanText
        # 	text_far _CinnabarPokecenterGentlemanText

        # 	text_end

        # 

        # LABEL: CinnabarPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist


