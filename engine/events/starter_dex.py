class Z80_engine_events_starter_dex:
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
        # ; this function temporarily makes the starters (and Ivysaur) owned

        # ; so that the full Pokedex information gets displayed in Oak's lab

        # LABEL: StarterDex
        self.A = 1 << (DEX_BULBASAUR - 1) | 1 << (DEX_IVYSAUR - 1) | 1 << (DEX_CHARMANDER - 1) | 1 << (DEX_SQUIRTLE - 1)
        # 	ld [wPokedexOwned], a

        # 	predef ShowPokedexData

        self.A = 0
        # 	ld [wPokedexOwned], a

        return

