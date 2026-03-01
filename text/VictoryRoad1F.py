class Z80_text_VictoryRoad1F:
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
        # LABEL: _VictoryRoad1FCooltrainerFBattleText:
        # 	text "I wonder if you"

        # 	line "are good enough"

        # 	cont "for me!"

        # 	done

        # 

        # LABEL: _VictoryRoad1FCooltrainerFEndBattleText:
        # 	text "I"

        # 	line "lost out!"

        # 	prompt

        # 

        # LABEL: _VictoryRoad1FCooltrainerFAfterBattleText:
        # 	text "I never wanted to"

        # 	line "lose to anybody!"

        # 	done

        # 

        # LABEL: _VictoryRoad1FCooltrainerMBattleText:
        # 	text "I can see you're"

        # 	line "good! Let me see"

        # 	cont "exactly how good!"

        # 	done

        # 

        # LABEL: _VictoryRoad1FCooltrainerMEndBattleText:
        # 	text "I"

        # 	line "had a chance..."

        # 	prompt

        # 

        # LABEL: _VictoryRoad1FCooltrainerMAfterBattleText:
        # 	text "I concede, you're"

        # 	line "better than me!"

        # 	done


