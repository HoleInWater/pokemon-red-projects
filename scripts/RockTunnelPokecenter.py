class Z80_scripts_RockTunnelPokecenter:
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
        # LABEL: RockTunnelPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: RockTunnelPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const RockTunnelPokecenterNurseText,            TEXT_ROCKTUNNELPOKECENTER_NURSE

        # 	dw_const RockTunnelPokecenterGentlemanText,        TEXT_ROCKTUNNELPOKECENTER_GENTLEMAN

        # 	dw_const RockTunnelPokecenterFisherText,           TEXT_ROCKTUNNELPOKECENTER_FISHER

        # 	dw_const RockTunnelPokecenterLinkReceptionistText, TEXT_ROCKTUNNELPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: RockTunnelPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: RockTunnelPokecenterGentlemanText
        # 	text_far _RockTunnelPokecenterGentlemanText

        # 	text_end

        # 

        # LABEL: RockTunnelPokecenterFisherText
        # 	text_far _RockTunnelPokecenterFisherText

        # 	text_end

        # 

        # LABEL: RockTunnelPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist


