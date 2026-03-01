class Z80_text_Daycare:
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
        # LABEL: _DaycareGentlemanIntroText:
        # 	text "I run a DAYCARE."

        # 	line "Would you like me"

        # 	cont "to raise one of"

        # 	cont "your #MON?"

        # 	done

        # 

        # LABEL: _DaycareGentlemanWhichMonText:
        # 	text "Which #MON"

        # 	line "should I raise?"

        # 	prompt

        # 

        # LABEL: _DaycareGentlemanWillLookAfterMonText:
        # 	text "Fine, I'll look"

        # 	line "after @"

        # 	text_ram wNameBuffer

        # 	text_start

        # 	cont "for a while."

        # 	prompt

        # 

        # LABEL: _DaycareGentlemanComeSeeMeInAWhileText:
        # 	text "Come see me in"

        # 	line "a while."

        # 	done

        # 

        # LABEL: _DaycareGentlemanMonHasGrownText:
        # 	text "Your @"

        # 	text_ram wNameBuffer

        # 	text_start

        # 	line "has grown a lot!"

        # 

        # 	para "By level, it's"

        # 	line "grown by @"

        # 	text_decimal wDayCareNumLevelsGrown, 1, 3

        # 	text "!"

        # 

        # 	para "Aren't I great?"

        # 	prompt

        # 

        # LABEL: _DaycareGentlemanOweMoneyText:
        # 	text "You owe me ¥@"

        # 	text_bcd wDayCareTotalCost, 2 | LEADING_ZEROES | LEFT_ALIGN

        # 	text_start

        # 	line "for the return"

        # 	cont "of this #MON."

        # 	done

        # 

        # LABEL: _DaycareGentlemanGotMonBackText:
        # 	text "<PLAYER> got"

        # 	line "@"

        # 	text_ram wDayCareMonName

        # 	text " back!"

        # 	done

        # 

        # LABEL: _DaycareGentlemanMonNeedsMoreTimeText:
        # 	text "Back already?"

        # 	line "Your @"

        # 	text_ram wNameBuffer

        # 	text_start

        # 	cont "needs some more"

        # 	cont "time with me."

        # 	prompt


