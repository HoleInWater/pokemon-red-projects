class Z80_engine_events_heal_party:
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
        # LABEL: HealParty
        # ; Restore HP and PP.

        # 

        self.HL = wPartySpecies
        self.DE = wPartyMon1HP
        # .healmon

        self.A = [hli]
        # Compare A with $ff
        # Jump to z, .done
        # 

        # Stack operation: push hl
        # Stack operation: push de
        # 

        self.HL = wPartyMon1Status - wPartyMon1HP
        self.HL = (self.HL + DE) & 0xFF
        self.A = 0
        # 	ld [hl], a

        # 

        # Stack operation: push de
        self.B = NUM_MOVES  #  A Pokémon has 4 moves
        # .pp

        self.HL = wPartyMon1Moves - wPartyMon1HP
        self.HL = (self.HL + DE) & 0xFF
        # 

        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .nextmove
        # 

        self.A = (self.A - 1) & 0xFF
        self.HL = wPartyMon1PP - wPartyMon1HP
        self.HL = (self.HL + DE) & 0xFF
        # 

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 

        self.HL = Moves
        self.BC = 0xMOVE_LENGT
        # self.AddNTimes()
        self.DE = wMoveData
        self.A = BANK(Moves)
        # self.FarCopyData()
        self.A = [wMoveData + MOVE_PP]
        # 

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        # 

        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: push bc
        self.B = self.A
        self.A = [hl]
        self.A = self.A & PP_UP_MASK
        # 	add b

        # 	ld [hl], a

        # Stack operation: pop bc
        # 

        # .nextmove

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .pp
        # Stack operation: pop de
        # 

        self.HL = wPartyMon1MaxHP - wPartyMon1HP
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        # 

        # Stack operation: pop de
        # Stack operation: pop hl
        # 

        # Stack operation: push hl
        self.BC = wPartyMon2 - wPartyMon1
        self.H = self.D
        self.L = self.E
        self.HL = (self.HL + BC) & 0xFF
        self.D = self.H
        self.E = self.L
        # Stack operation: pop hl
        # Jump to .healmon
        # 

        # .done

        self.A = 0
        # 	ld [wWhichPokemon], a

        # 	ld [wUsingPPUp], a

        # 

        self.A = [wPartyCount]
        self.B = self.A
        # .ppup

        # Stack operation: push bc
        # self.RestoreBonusPP()
        # Stack operation: pop bc
        self.HL = wWhichPokemon
        # 	inc [hl]

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .ppup
        return

