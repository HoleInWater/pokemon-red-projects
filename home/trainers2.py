class Z80_home_trainers2:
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
        # LABEL: GetTrainerInformation:
        # self.GetTrainerName()
        self.A = [wLinkState]
        self.A = self.A & self.A
        # Jump to nz, .linkBattle
        self.A = BANK(TrainerPicAndMoneyPointers)
        # self.BankswitchHome()
        self.A = [wTrainerClass]
        self.A = (self.A - 1) & 0xFF
        self.HL = TrainerPicAndMoneyPointers
        self.BC = 0x5
        # self.AddNTimes()
        self.DE = wTrainerPicPointer
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        self.DE = wTrainerBaseMoney
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        # Jump to BankswitchBack
        # .linkBattle

        self.HL = wTrainerPicPointer
        self.DE = RedPicFront
        # 	ld [hl], e

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], d

        return
        # 

        # LABEL: GetTrainerName:
        # 	farjp GetTrainerName_


