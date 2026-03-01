class Z80_engine_events_evolve_trade:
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
        # LABEL: InGameTrade_CheckForTradeEvo
        # ; In Japanese Blue, TradeMons include a Graveler and a Haunter,

        # ; both of which have Japanese names that start with "ゴ",

        # ; which is what this routine originally checked in that game.

        # ; For English Red and Blue, this routine was adjusted for

        # ; Graveler's English name and Haunter's early English name "Spectre".

        # ; The final release replaced Graveler and Haunter in TradeMons.

        self.A = [wInGameTradeReceiveMonName]
        # Compare A with "G"  #  GRAVELER
        # Jump to z, .nameMatched
        # 	; "SPECTRE" (HAUNTER)

        # Compare A with "S"
        # 	ret nz

        self.A = [wInGameTradeReceiveMonName + 1]
        # Compare A with "P"
        # 	ret nz

        # .nameMatched

        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        # 	ld [wWhichPokemon], a

        self.A = TRUE
        # 	ld [wForceEvolution], a

        self.A = LINK_STATE_TRADING
        # 	ld [wLinkState], a

        # 	callfar TryEvolvingMon

        self.A = 0  #  LINK_STATE_NONE
        # 	ld [wLinkState], a

        # Jump to PlayDefaultMusic

