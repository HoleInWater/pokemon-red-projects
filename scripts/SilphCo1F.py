class Z80_scripts_SilphCo1F:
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
        # LABEL: SilphCo1F_Script
        # self.EnableAutoTextBoxDrawing()
        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        # 	ret z

        # 	CheckAndSetEvent EVENT_SILPH_CO_RECEPTIONIST_AT_DESK

        # 	ret nz

        self.A = HS_SILPH_CO_1F_RECEPTIONIST
        # 	ld [wMissableObjectIndex], a

        # 	predef_jump ShowObject

        # 

        # LABEL: SilphCo1F_TextPointers
        # 	def_text_pointers

        # 	dw_const SilphCo1FLinkReceptionistText, TEXT_SILPHCO1F_LINK_RECEPTIONIST

        # 

        # LABEL: SilphCo1FLinkReceptionistText
        # 	text_far _SilphCo1FLinkReceptionistText

        # 	text_end


