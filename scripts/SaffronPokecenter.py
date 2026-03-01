class Z80_scripts_SaffronPokecenter:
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
        # LABEL: SaffronPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: SaffronPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const SaffronPokecenterNurseText,            TEXT_SAFFRONPOKECENTER_NURSE

        # 	dw_const SaffronPokecenterBeautyText,           TEXT_SAFFRONPOKECENTER_BEAUTY

        # 	dw_const SaffronPokecenterGentlemanText,        TEXT_SAFFRONPOKECENTER_GENTLEMAN

        # 	dw_const SaffronPokecenterLinkReceptionistText, TEXT_SAFFRONPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: SaffronPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: SaffronPokecenterBeautyText
        # 	text_far _SaffronPokecenterBeautyText

        # 	text_end

        # 

        # LABEL: SaffronPokecenterGentlemanText
        # 	text_far _SaffronPokecenterGentlemanText

        # 	text_end

        # 

        # LABEL: SaffronPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist


