class Z80_scripts_UndergroundPathRoute7Copy:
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
        # LABEL: UndergroundPathRoute7Copy_Script
        self.A = ROUTE_7
        # 	ld [wLastMap], a

        return
        # 

        # LABEL: UndergroundPathRoute7Copy_TextPointers
        # 	def_text_pointers

        # 	dw_const UndergroundPathRoute7CopyUnusedGirlText,          TEXT_UNDERGROUNDPATHROUTE7COPY_UNUSED_GIRL

        # 	dw_const UndergroundPathRoute7CopyUnusedMiddleAgedManText, TEXT_UNDERGROUNDPATHROUTE7COPY_UNUSED_MIDDLE_AGED_MAN

        # 

        # LABEL: UndergroundPathRoute7CopyUnusedGirlText
        # 	text_far _UndergroundPathRoute7CopyUnusedGirlText

        # 	text_end

        # 

        # LABEL: UndergroundPathRoute7CopyUnusedTeamRocketHadAHideoutText
        # 	text_far _UndergroundPathRoute7CopyUnusedTeamRocketHadAHideoutText

        # 	text_end

        # 

        # LABEL: UndergroundPathRoute7CopyUnusedMiddleAgedManText
        # 	text_far _UndergroundPathRoute7CopyUnusedMiddleAgedManText

        # 	text_end

        # 

        # LABEL: UndergroundPathRoute7CopyUnusedGoesUnderSaffronText
        # 	text_far _UndergroundPathRoute7CopyUnusedGoesUnderSaffronText

        # 	text_end


