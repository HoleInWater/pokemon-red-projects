class Z80_engine_pokemon_load_mon_data:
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
        # LABEL: LoadMonData_:
        # ; Load monster [wWhichPokemon] from list [wMonDataLocation]:

        # ;  0: partymon

        # ;  1: enemymon

        # ;  2: boxmon

        # ;  3: daycaremon

        # ; Return monster id at wCurPartySpecies and its data at wLoadedMon.

        # ; Also load base stats at wMonHeader for convenience.

        # 

        self.A = [wDayCareMonSpecies]
        # 	ld [wCurPartySpecies], a

        self.A = [wMonDataLocation]
        # Compare A with DAYCARE_DATA
        # Jump to z, .GetMonHeader
        # 

        self.A = [wWhichPokemon]
        self.E = self.A
        # 	callfar GetMonSpecies

        # 

        # .GetMonHeader

        self.A = [wCurPartySpecies]
        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        # 

        self.HL = wPartyMons
        self.BC = wPartyMon2 - wPartyMon1
        self.A = [wMonDataLocation]
        # Compare A with ENEMY_PARTY_DATA
        # Jump to c, .getMonEntry
        # 

        self.HL = wEnemyMons
        # Jump to z, .getMonEntry
        # 

        # Compare A with 2
        self.HL = wBoxMons
        self.BC = wBoxMon2 - wBoxMon1
        # Jump to z, .getMonEntry
        # 

        self.HL = wDayCareMon
        # Jump to .copyMonData
        # 

        # .getMonEntry

        self.A = [wWhichPokemon]
        # self.AddNTimes()
        # 

        # .copyMonData

        self.DE = wLoadedMon
        self.BC = wPartyMon2 - wPartyMon1
        # Jump to CopyData

