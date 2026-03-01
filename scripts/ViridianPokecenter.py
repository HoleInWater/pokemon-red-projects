class Z80_scripts_ViridianPokecenter:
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
        # LABEL: ViridianPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: ViridianPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const ViridianPokecenterNurseText,            TEXT_VIRIDIANPOKECENTER_NURSE

        # 	dw_const ViridianPokecenterGentlemanText,        TEXT_VIRIDIANPOKECENTER_GENTLEMAN

        # 	dw_const ViridianPokecenterCooltrainerMText,     TEXT_VIRIDIANPOKECENTER_COOLTRAINER_M

        # 	dw_const ViridianPokecenterLinkReceptionistText, TEXT_VIRIDIANPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: ViridianPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: ViridianPokecenterGentlemanText
        # 	text_far _ViridianPokecenterGentlemanText

        # 	text_end

        # 

        # LABEL: ViridianPokecenterCooltrainerMText
        # 	text_far _ViridianPokecenterCooltrainerMText

        # 	text_end

        # 

        # LABEL: ViridianPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist


