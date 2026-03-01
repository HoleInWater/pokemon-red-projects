class Z80_engine_items_tmhm:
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
        # ; checks if the mon in [wWhichPokemon] already knows the move in [wMoveNum]

        # LABEL: CheckIfMoveIsKnown
        self.A = [wWhichPokemon]
        self.HL = wPartyMon1Moves
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.A = [wMoveNum]
        self.B = self.A
        self.C = NUM_MOVES
        # .loop

        self.A = [hli]
        # Compare A with b
        # Jump to z, .alreadyKnown  #  found a match
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        self.A = self.A & self.A
        return
        # .alreadyKnown

        self.HL = AlreadyKnowsText
        # self.PrintText()
        # 	scf

        return
        # 

        # LABEL: AlreadyKnowsText
        # 	text_far _AlreadyKnowsText

        # 	text_end


