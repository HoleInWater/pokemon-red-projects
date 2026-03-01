class Z80_text_Route16Gate1F:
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
        # LABEL: _Route16Gate1FGuardNoPedestriansAllowedText:
        # 	text "No pedestrians"

        # 	line "are allowed on"

        # 	cont "CYCLING ROAD!"

        # 	done

        # 

        # LABEL: _Route16Gate1FGuardCyclingRoadExplanationText:
        # 	text "CYCLING ROAD is a"

        # 	line "downhill course"

        # 	cont "by the sea. It's"

        # 	cont "a great ride."

        # 	done

        # 

        # LABEL: _Route16Gate1FGuardWaitUpText:
        # 	text "Excuse me! Wait"

        # 	line "up please!"

        # 	done

        # 

        # LABEL: _Route16Gate1FGamblerText:
        # 	text "How'd you get in?"

        # 	line "Good effort!"

        # 	done


