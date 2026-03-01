class Z80_engine_pokemon_remove_mon:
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
        # LABEL: _RemovePokemon:
        self.HL = wPartyCount
        self.A = [wRemoveMonFromBox]
        self.A = self.A & self.A
        # Jump to z, .usePartyCount
        self.HL = wBoxCount
        # .usePartyCount

        self.A = [hl]
        self.A = (self.A - 1) & 0xFF
        # 	ld [hli], a

        self.A = [wWhichPokemon]
        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.E = self.L
        self.D = self.H
        self.DE = (self.DE + 1) & 0xFF
        # .shiftMonSpeciesLoop

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [hli], a

        self.A = (self.A + 1) & 0xFF  #  reached terminator?
        # Jump to nz, .shiftMonSpeciesLoop  #  if not, continue shifting species
        self.HL = wPartyMonOT
        self.D = PARTY_LENGTH - 1  #  max number of pokemon to shift
        self.A = [wRemoveMonFromBox]
        self.A = self.A & self.A
        # Jump to z, .usePartyMonOTs
        self.HL = wBoxMonOT
        self.D = MONS_PER_BOX - 1
        # .usePartyMonOTs

        self.A = [wWhichPokemon]
        # self.SkipFixedLengthTextEntries()
        self.A = [wWhichPokemon]
        # Compare A with d  #  are we removing the last pokemon?
        # Jump to nz, .notRemovingLastMon  #  if not, shift the pokemon below
        # 	ld [hl], $ff ; else, write the terminator and return

        return
        # .notRemovingLastMon

        self.D = self.H
        self.E = self.L
        self.BC = 0xNAME_LENGT
        self.HL = (self.HL + BC) & 0xFF
        self.BC = wPartyMonNicks
        self.A = [wRemoveMonFromBox]
        self.A = self.A & self.A
        # Jump to z, .usePartyMonNicks
        self.BC = wBoxMonNicks
        # .usePartyMonNicks

        # self.CopyDataUntil()
        self.HL = wPartyMons
        self.BC = wPartyMon2 - wPartyMon1
        self.A = [wRemoveMonFromBox]
        self.A = self.A & self.A
        # Jump to z, .usePartyMonStructs
        self.HL = wBoxMons
        self.BC = wBoxMon2 - wBoxMon1
        # .usePartyMonStructs

        self.A = [wWhichPokemon]
        # self.AddNTimes()  #  get address of the pokemon removed
        self.D = self.H  #  store in de for CopyDataUntil
        self.E = self.L
        self.A = [wRemoveMonFromBox]
        self.A = self.A & self.A
        # Jump to z, .copyUntilPartyMonOTs
        self.BC = wBoxMon2 - wBoxMon1
        self.HL = (self.HL + BC) & 0xFF  #  get address of pokemon after the pokemon removed
        self.BC = wBoxMonOT  #  address of when to stop copying
        # Jump to .continue
        # .copyUntilPartyMonOTs

        self.BC = wPartyMon2 - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF  #  get address of pokemon after the pokemon removed
        self.BC = wPartyMonOT  #  address of when to stop copying
        # .continue

        # self.CopyDataUntil()  #  shift all pokemon data after the removed mon to the removed mon's location
        self.HL = wPartyMonNicks
        self.A = [wRemoveMonFromBox]
        self.A = self.A & self.A
        # Jump to z, .usePartyMonNicks2
        self.HL = wBoxMonNicks
        # .usePartyMonNicks2

        self.BC = 0xNAME_LENGT
        self.A = [wWhichPokemon]
        # self.AddNTimes()
        self.D = self.H
        self.E = self.L
        self.BC = 0xNAME_LENGT
        self.HL = (self.HL + BC) & 0xFF
        self.BC = wPartyMonNicksEnd
        self.A = [wRemoveMonFromBox]
        self.A = self.A & self.A
        # Jump to z, .copyUntilPartyMonNicksEnd
        self.BC = wBoxMonNicksEnd
        # .copyUntilPartyMonNicksEnd

        # Jump to CopyDataUntil

