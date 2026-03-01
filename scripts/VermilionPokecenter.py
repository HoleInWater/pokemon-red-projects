class Z80_scripts_VermilionPokecenter:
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
        # LABEL: VermilionPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: VermilionPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const VermilionPokecenterNurseText,            TEXT_VERMILIONPOKECENTER_NURSE

        # 	dw_const VermilionPokecenterFishingGuruText,      TEXT_VERMILIONPOKECENTER_FISHING_GURU

        # 	dw_const VermilionPokecenterSailorText,           TEXT_VERMILIONPOKECENTER_SAILOR

        # 	dw_const VermilionPokecenterLinkReceptionistText, TEXT_VERMILIONPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: VermilionPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: VermilionPokecenterFishingGuruText
        # 	text_far _VermilionPokecenterFishingGuruText

        # 	text_end

        # 

        # LABEL: VermilionPokecenterSailorText
        # 	text_far _VermilionPokecenterSailorText

        # 	text_end

        # 

        # LABEL: VermilionPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist


