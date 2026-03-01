class Z80_text_Route23:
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
        # LABEL: _Route23YouDontHaveTheBadgeYetText:
        # 	text "You can pass here"

        # 	line "only if you have"

        # 	cont "the @"

        # 	text_ram wNameBuffer

        # 	text "!"

        # 

        # 	para "You don't have the"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text " yet!"

        # 

        # 	para "You have to have"

        # 	line "it to get to"

        # 	cont "#MON LEAGUE!@"

        # 	text_end

        # 

        # LABEL: _Route23OhThatIsTheBadgeText:
        # 	text "You can pass here"

        # 	line "only if you have"

        # 	cont "the @"

        # 	text_ram wNameBuffer

        # 	text "!"

        # 

        # 	para "Oh! That is the"

        # 	line "@"

        # 	text_ram wNameBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _Route23GoRightAheadText:
        # 	text_start

        # 

        # 	para "OK then! Please,"

        # 	line "go right ahead!"

        # 	done

        # 

        # LABEL: _Route23VictoryRoadGateSignText:
        # 	text "VICTORY ROAD GATE"

        # 	line "- #MON LEAGUE"

        # 	done


