class Z80_data_battle_always_happen_effects:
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
        # LABEL: AlwaysHappenSideEffects
        # ; Attacks that aren't finished after they faint the opponent.

        # 	db DRAIN_HP_EFFECT

        # 	db EXPLODE_EFFECT

        # 	db DREAM_EATER_EFFECT

        # 	db PAY_DAY_EFFECT

        # 	db TWO_TO_FIVE_ATTACKS_EFFECT

        # 	db EFFECT_1E

        # 	db ATTACK_TWICE_EFFECT

        # 	db RECOIL_EFFECT

        # 	db TWINEEDLE_EFFECT

        # 	db RAGE_EFFECT

        # 	db -1 ; end


