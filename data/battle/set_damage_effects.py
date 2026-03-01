class Z80_data_battle_set_damage_effects:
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
        # LABEL: SetDamageEffects
        # ; moves that do damage but not through normal calculations

        # ; e.g., Super Fang, Psywave

        # 	db SUPER_FANG_EFFECT

        # 	db SPECIAL_DAMAGE_EFFECT

        # 	db -1 ; end


