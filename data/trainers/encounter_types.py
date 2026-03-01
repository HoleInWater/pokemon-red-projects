class Z80_data_trainers_encounter_types:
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
        # LABEL: FemaleTrainerList:
        # 	db OPP_LASS

        # 	db OPP_JR_TRAINER_F

        # 	db OPP_BEAUTY

        # 	db OPP_COOLTRAINER_F

        # 	db -1 ; end

        # 

        # LABEL: EvilTrainerList:
        # 	db OPP_UNUSED_JUGGLER

        # 	db OPP_GAMBLER

        # 	db OPP_ROCKER

        # 	db OPP_JUGGLER

        # 	db OPP_CHIEF

        # 	db OPP_SCIENTIST

        # 	db OPP_GIOVANNI

        # 	db OPP_ROCKET

        # 	db -1 ; end


