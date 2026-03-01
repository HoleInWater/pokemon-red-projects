class Z80_home_bankswitch:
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
        # LABEL: BankswitchHome:
        # ; switches to bank # in a

        # ; Only use this when in the home bank!

        # 	ld [wBankswitchHomeTemp], a

        # 	ldh a, [hLoadedROMBank]

        # 	ld [wBankswitchHomeSavedROMBank], a

        self.A = [wBankswitchHomeTemp]
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # LABEL: BankswitchBack:
        # ; returns from BankswitchHome

        self.A = [wBankswitchHomeSavedROMBank]
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return
        # 

        # LABEL: Bankswitch:
        # ; self-contained bankswitch, use this when not in the home bank

        # ; switches to the bank in b

        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = self.B
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.BC = .Return
        # Stack operation: push bc
        # Jump to hl
        # .Return

        # Stack operation: pop bc
        self.A = self.B
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        return

