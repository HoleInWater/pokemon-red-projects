class Z80_data_battle_residual_effects_1:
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
        # ; These are move effects (second value from the Moves table in bank $E).

        # LABEL: ResidualEffects1
        # ; most non-side effects

        # 	db CONVERSION_EFFECT

        # 	db HAZE_EFFECT

        # 	db SWITCH_AND_TELEPORT_EFFECT

        # 	db MIST_EFFECT

        # 	db FOCUS_ENERGY_EFFECT

        # 	db CONFUSION_EFFECT

        # 	db HEAL_EFFECT

        # 	db TRANSFORM_EFFECT

        # 	db LIGHT_SCREEN_EFFECT

        # 	db REFLECT_EFFECT

        # 	db POISON_EFFECT

        # 	db PARALYZE_EFFECT

        # 	db SUBSTITUTE_EFFECT

        # 	db MIMIC_EFFECT

        # 	db LEECH_SEED_EFFECT

        # 	db SPLASH_EFFECT

        # 	db -1 ; end


