class Z80_text_CeladonDiner:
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
        # LABEL: _CeladonDinerCookText:
        # 	text "Hi!"

        # 

        # 	para "We're taking a"

        # 	line "break now."

        # 	done

        # 

        # LABEL: _CeladonDinerMiddleAgedWomanText:
        # 	text "My #MON are"

        # 	line "weak, so I often"

        # 	cont "have to go to the"

        # 	cont "DRUG STORE."

        # 	done

        # 

        # LABEL: _CeladonDinerMiddleAgedManText:
        # 	text "Psst! There's a"

        # 	line "basement under"

        # 	cont "the GAME CORNER."

        # 	done

        # 

        # LABEL: _CeladonDinerFisherText:
        # 	text "Munch..."

        # 

        # 	para "The man at that"

        # 	line "table lost it all"

        # 	cont "at the slots."

        # 	done

        # 

        # LABEL: _CeladonDinerGymGuideImFlatOutBustedText:
        # 	text "Go ahead! Laugh!"

        # 

        # 	para "I'm flat out"

        # 	line "busted!"

        # 

        # 	para "No more slots for"

        # 	line "me! I'm going"

        # 	cont "straight!"

        # 

        # 	para "Here! I won't be"

        # 	line "needing this any-"

        # 	cont "more!"

        # 	prompt

        # 

        # LABEL: _CeladonDinerGymGuideReceivedCoinCaseText:
        # 	text "<PLAYER> received"

        # 	line "a @"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _CeladonDinerGymGuideCoinCaseNoRoomText:
        # 	text "Make room for"

        # 	line "this!"

        # 	done

        # 

        # LABEL: _CeladonDinerGymGuideWinItBackText:
        # 	text "I always thought"

        # 	line "I was going to"

        # 	cont "win it back..."

        # 	done


