class Z80_data_battle_stat_mod_names:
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
        # ; Stats that move effects can raise or lower

        # ; The relevant move effect IDs correspond to the stats

        # 

        # LABEL: StatModTextStrings
        # 	list_start

        # 	li "ATTACK"

        # 	li "DEFENSE"

        # 	li "SPEED"

        # 	li "SPECIAL"

        # 	assert_list_length SPECIAL_DOWN_SIDE_EFFECT - ATTACK_DOWN_SIDE_EFFECT + 1

        # 	li "ACCURACY"

        # 	li "EVADE"

        # 	assert_list_length NUM_STAT_MODS - 2 ; two bytes are unused

        # 	assert_list_length EVASION_UP1_EFFECT - ATTACK_UP1_EFFECT + 1

        # 	assert_list_length EVASION_DOWN1_EFFECT - ATTACK_DOWN1_EFFECT + 1

        # 	assert_list_length EVASION_UP2_EFFECT - ATTACK_UP2_EFFECT + 1

        # 	assert_list_length EVASION_DOWN2_EFFECT - ATTACK_DOWN2_EFFECT + 1


