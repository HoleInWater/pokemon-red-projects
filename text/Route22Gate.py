class Z80_text_Route22Gate:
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
        # LABEL: _Route22GateGuardNoBoulderbadgeText:
        # 	text "Only truly skilled"

        # 	line "trainers are"

        # 	cont "allowed through."

        # 

        # 	para "You don't have the"

        # 	line "BOULDERBADGE yet!@"

        # 	text_end

        # 

        # LABEL: _Route22GateGuardICantLetYouPassText:
        # 	text_start

        # 

        # 	para "The rules are"

        # 	line "rules. I can't"

        # 	cont "let you pass."

        # 	done

        # 

        # LABEL: _Route22GateGuardGoRightAheadText:
        # 	text "Oh! That is the"

        # 	line "BOULDERBADGE!"

        # 	cont "Go right ahead!@"

        # 	text_end


