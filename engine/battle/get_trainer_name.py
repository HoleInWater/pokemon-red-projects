class Z80_engine_battle_get_trainer_name:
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
        # LABEL: GetTrainerName_:
        self.HL = wLinkEnemyTrainerName
        self.A = [wLinkState]
        self.A = self.A & self.A
        # Jump to nz, .foundName
        self.HL = wRivalName
        self.A = [wTrainerClass]
        # Compare A with RIVAL1
        # Jump to z, .foundName
        # Compare A with RIVAL2
        # Jump to z, .foundName
        # Compare A with RIVAL3
        # Jump to z, .foundName
        # 	ld [wNameListIndex], a

        self.A = TRAINER_NAME
        # 	ld [wNameListType], a

        self.A = BANK(TrainerNames)
        # 	ld [wPredefBank], a

        # self.GetName()
        self.HL = wNameBuffer
        # .foundName

        self.DE = wTrainerName
        self.BC = 0xITEM_NAME_LENGT
        # Jump to CopyData

