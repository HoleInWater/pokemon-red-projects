class Z80_text_Route18Gate1F:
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
        # LABEL: _Route18Gate1FGuardYouNeedABicycleText:
        # 	text "You need a BICYCLE"

        # 	line "for CYCLING ROAD!"

        # 	done

        # 

        # LABEL: _Route18Gate1FGuardCyclingRoadUphillText:
        # 	text "CYCLING ROAD is"

        # 	line "all uphill from"

        # 	cont "here."

        # 	done

        # 

        # LABEL: _Route18Gate1FGuardExcuseMeText:
        # 	text "Excuse me!"

        # 	done


