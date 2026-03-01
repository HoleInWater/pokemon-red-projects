class Z80_engine_pokemon_set_types:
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
        # ; updates the types of a party mon (pointed to in hl) to the ones of the mon specified in [wPokedexNum]

        # LABEL: SetPartyMonTypes
        # self.GetPredefRegisters()
        self.BC = wPartyMon1Type - wPartyMon1  #  $5
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wPokedexNum]
        # 	ld [wCurSpecies], a

        # Stack operation: push hl
        # self.GetMonHeader()
        # Stack operation: pop hl
        self.A = [wMonHType1]
        # 	ld [hli], a

        self.A = [wMonHType2]
        # 	ld [hl], a

        return

