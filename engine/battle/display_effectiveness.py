class Z80_engine_battle_display_effectiveness:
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
        # LABEL: DisplayEffectiveness
        self.A = [wDamageMultipliers]
        self.A = self.A & $7F
        # Compare A with EFFECTIVE
        # 	ret z

        self.HL = SuperEffectiveText
        # Jump to nc, .done
        self.HL = NotVeryEffectiveText
        # .done

        # Jump to PrintText
        # 

        # LABEL: SuperEffectiveText
        # 	text_far _SuperEffectiveText

        # 	text_end

        # 

        # LABEL: NotVeryEffectiveText
        # 	text_far _NotVeryEffectiveText

        # 	text_end


