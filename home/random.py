class Z80_home_random:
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
        # LABEL: Random:
        # ; Return a random number in a.

        # ; For battles, use BattleRandom.

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	farcall Random_

        # 	ldh a, [hRandomAdd]

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return

