class Z80_scripts_FuchsiaPokecenter:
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
        # LABEL: FuchsiaPokecenter_Script
        # self.Serial_TryEstablishingExternallyClockedConnection()
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: FuchsiaPokecenter_TextPointers
        # 	def_text_pointers

        # 	dw_const FuchsiaPokecenterNurseText,            TEXT_FUCHSIAPOKECENTER_NURSE

        # 	dw_const FuchsiaPokecenterRockerText,           TEXT_FUCHSIAPOKECENTER_ROCKER

        # 	dw_const FuchsiaPokecenterCooltrainerFText,     TEXT_FUCHSIAPOKECENTER_COOLTRAINER_F

        # 	dw_const FuchsiaPokecenterLinkReceptionistText, TEXT_FUCHSIAPOKECENTER_LINK_RECEPTIONIST

        # 

        # LABEL: FuchsiaPokecenterNurseText
        # 	script_pokecenter_nurse

        # 

        # LABEL: FuchsiaPokecenterRockerText
        # 	text_far _FuchsiaPokecenterRockerText

        # 	text_end

        # 

        # LABEL: FuchsiaPokecenterCooltrainerFText
        # 	text_far _FuchsiaPokecenterCooltrainerFText

        # 	text_end

        # 

        # LABEL: FuchsiaPokecenterLinkReceptionistText
        # 	script_cable_club_receptionist


