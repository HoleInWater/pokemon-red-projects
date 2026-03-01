class Z80_scripts_LavenderPokecenter:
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
        # LABEL: LavenderPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: LavenderPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const LavenderPokecenterNurseText,            TEXT_LAVENDERPOKECENTER_NURSE

        # 	dw_const LavenderPokecenterGentlemanText,        TEXT_LAVENDERPOKECENTER_GENTLEMAN

        # 	dw_const LavenderPokecenterLittleGirlText,       TEXT_LAVENDERPOKECENTER_LITTLE_GIRL

        # 	dw_const LavenderPokecenterLinkReceptionistText, TEXT_LAVENDERPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: LavenderPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist

        # 

        # LABEL: LavenderPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: LavenderPokecenterGentlemanText
        # 	text_far _LavenderPokecenterGentlemanText

        # 	text_end

        # 

        # LABEL: LavenderPokecenterLittleGirlText
        # 	text_far _LavenderPokecenterLittleGirlText

        # 	text_end


