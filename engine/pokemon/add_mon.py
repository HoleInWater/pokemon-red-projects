class Z80_engine_pokemon_add_mon:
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
        # LABEL: _AddPartyMon:
        # ; Adds a new mon to the player's or enemy's party.

        # ; [wMonDataLocation] is used in an unusual way in this function.

        # ; If the lower nybble is 0, the mon is added to the player's party, else the enemy's.

        # ; If the entire value is 0, then the player is allowed to name the mon.

        self.DE = wPartyCount
        self.A = [wMonDataLocation]
        self.A = self.A & $F
        # Jump to z, .next
        self.DE = wEnemyPartyCount
        # .next

        self.A = [de]
        self.A = (self.A + 1) & 0xFF
        # Compare A with PARTY_LENGTH + 1
        # 	ret nc ; return if the party is already full

        # 	ld [de], a

        self.A = [de]
        # 	ldh [hNewPartyLength], a

        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF
        # .noCarry

        self.A = [wCurPartySpecies]
        # 	ld [de], a ; write species of new mon in party list

        self.DE = (self.DE + 1) & 0xFF
        self.A = 0xff  #  terminator
        # 	ld [de], a

        self.HL = wPartyMonOT
        self.A = [wMonDataLocation]
        self.A = self.A & $F
        # Jump to z, .next2
        self.HL = wEnemyMonOT
        # .next2

        # 	ldh a, [hNewPartyLength]

        self.A = (self.A - 1) & 0xFF
        # self.SkipFixedLengthTextEntries()
        self.D = self.H
        self.E = self.L
        self.HL = wPlayerName
        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.A = [wMonDataLocation]
        self.A = self.A & self.A
        # Jump to nz, .skipNaming
        self.HL = wPartyMonNicks
        # 	ldh a, [hNewPartyLength]

        self.A = (self.A - 1) & 0xFF
        # self.SkipFixedLengthTextEntries()
        self.A = NAME_MON_SCREEN
        # 	ld [wNamingScreenType], a

        # 	predef AskName

        # .skipNaming

        self.HL = wPartyMons
        self.A = [wMonDataLocation]
        self.A = self.A & $F
        # Jump to z, .next3
        self.HL = wEnemyMons
        # .next3

        # 	ldh a, [hNewPartyLength]

        self.A = (self.A - 1) & 0xFF
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.E = self.L
        self.D = self.H
        # Stack operation: push hl
        self.A = [wCurPartySpecies]
        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.HL = wMonHeader
        self.A = [hli]
        # 	ld [de], a ; species

        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: pop hl
        # Stack operation: push hl
        self.A = [wMonDataLocation]
        self.A = self.A & $F
        self.A = ATKDEFDV_TRAINER  #  set enemy trainer mon IVs to fixed average values
        self.B = SPDSPCDV_TRAINER
        # Jump to nz, .next4
        # 

        # ; If the mon is being added to the player's party, update the pokedex.

        self.A = [wCurPartySpecies]
        # 	ld [wPokedexNum], a

        # Stack operation: push de
        # 	predef IndexToPokedex

        # Stack operation: pop de
        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = FLAG_TEST
        self.HL = wPokedexOwned
        # self.FlagAction()
        self.A = self.C  #  whether the mon was already flagged as owned
        # 	ld [wUnusedAlreadyOwnedFlag], a

        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = FLAG_SET
        # Stack operation: push bc
        # self.FlagAction()
        # Stack operation: pop bc
        self.HL = wPokedexSeen
        # self.FlagAction()
        # 

        # Stack operation: pop hl
        # Stack operation: push hl
        # 

        self.A = [wIsInBattle]
        self.A = self.A & self.A  #  is this a wild mon caught in battle?
        # Jump to nz, .copyEnemyMonData
        # 

        # ; Not wild.

        # self.Random()  #  generate random IVs
        self.B = self.A
        # self.Random()
        # 

        # .next4

        # Stack operation: push bc
        self.BC = wPartyMon1DVs - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        # 	ld [hli], a

        # 	ld [hl], b         ; write IVs

        self.BC = (wPartyMon1HPExp - 1) - (wPartyMon1DVs + 1)
        self.HL = (self.HL + BC) & 0xFF
        self.A = 1
        self.C = self.A
        self.A = 0
        self.B = self.A
        # self.CalcStat()  #  calc HP stat (set cur Hp to max HP)
        # 	ldh a, [hMultiplicand+1]

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ldh a, [hMultiplicand+2]

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = 0
        # 	ld [de], a         ; box level

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a         ; status ailments

        self.DE = (self.DE + 1) & 0xFF
        # Jump to .copyMonTypesAndMoves
        # .copyEnemyMonData

        self.BC = wEnemyMon1DVs - wEnemyMon1
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wEnemyMonDVs]  #  copy IVs from cur enemy mon
        # 	ld [hli], a

        self.A = [wEnemyMonDVs + 1]
        # 	ld [hl], a

        self.A = [wEnemyMonHP]  #  copy HP from cur enemy mon
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [wEnemyMonHP+1]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = 0
        # 	ld [de], a                ; box level

        self.DE = (self.DE + 1) & 0xFF
        self.A = [wEnemyMonStatus]  #  copy status ailments from cur enemy mon
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # .copyMonTypesAndMoves

        self.HL = wMonHTypes
        self.A = [hli]  #  type 1
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]  #  type 2
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]  #  catch rate (held item in gen 2)
        # 	ld [de], a

        self.HL = wMonHMoves
        self.A = [hli]
        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: push de
        # 	ld [de], a

        self.A = [hli]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        self.A = [hli]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        self.A = [hli]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        # Stack operation: push de
        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.A = 0
        # 	ld [wLearningMovesFromDayCare], a

        # 	predef WriteMonMoves

        # Stack operation: pop de
        self.A = [wPlayerID]  #  set trainer ID to player ID
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        self.A = [wPlayerID + 1]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        # Stack operation: push de
        self.A = [wCurEnemyLevel]
        self.D = self.A
        # 	callfar CalcExperience

        # Stack operation: pop de
        self.DE = (self.DE + 1) & 0xFF
        # 	ldh a, [hExperience] ; write experience

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ldh a, [hExperience + 1]

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ldh a, [hExperience + 2]

        # 	ld [de], a

        self.A = 0
        self.B = NUM_STATS * 2
        # .writeEVsLoop              ; set all EVs to 0

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .writeEVsLoop
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: pop hl
        # self.AddPartyMon_WriteMovePP()
        self.DE = (self.DE + 1) & 0xFF
        self.A = [wCurEnemyLevel]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .calcFreshStats
        self.HL = wEnemyMonMaxHP
        self.BC = 0xa
        # self.CopyData()  #  copy stats of cur enemy mon
        # Stack operation: pop hl
        # Jump to .done
        # .calcFreshStats

        # Stack operation: pop hl
        self.BC = wPartyMon1HPExp - 1 - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF
        self.B = 0x0
        # self.CalcStats()  #  calculate fresh set of stats
        # .done

        # 	scf

        return
        # 

        # LABEL: LoadMovePPs
        # self.GetPredefRegisters()
        # 	; fallthrough

        # LABEL: AddPartyMon_WriteMovePP
        self.B = NUM_MOVES
        # .pploop

        self.A = [hli]  #  read move ID
        self.A = self.A & self.A
        # Jump to z, .empty
        self.A = (self.A - 1) & 0xFF
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.HL = Moves
        self.BC = 0xMOVE_LENGT
        # self.AddNTimes()
        self.DE = wMoveData
        self.A = BANK(Moves)
        # self.FarCopyData()
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = [wMoveData + MOVE_PP]
        # .empty

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .pploop  #  there are still moves to read
        return
        # 

        # ; adds enemy mon [wCurPartySpecies] (at position [wWhichPokemon] in enemy list) to own party

        # ; used in the cable club trade center

        # LABEL: _AddEnemyMonToPlayerParty:
        self.HL = wPartyCount
        self.A = [hl]
        # Compare A with PARTY_LENGTH
        # 	scf

        # 	ret z            ; party full, return failure

        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a       ; add 1 to party members

        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wCurPartySpecies]
        # 	ld [hli], a      ; add mon as last list entry

        # 	ld [hl], $ff     ; write new sentinel

        self.HL = wPartyMons
        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.E = self.L
        self.D = self.H
        self.HL = wLoadedMon
        # self.CopyData()  #  write new mon's data (from wLoadedMon)
        self.HL = wPartyMonOT
        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        # self.SkipFixedLengthTextEntries()
        self.D = self.H
        self.E = self.L
        self.HL = wEnemyMonOT
        self.A = [wWhichPokemon]
        # self.SkipFixedLengthTextEntries()
        self.BC = 0xNAME_LENGT
        # self.CopyData()  #  write new mon's OT name (from an enemy mon)
        self.HL = wPartyMonNicks
        self.A = [wPartyCount]
        self.A = (self.A - 1) & 0xFF
        # self.SkipFixedLengthTextEntries()
        self.D = self.H
        self.E = self.L
        self.HL = wEnemyMonNicks
        self.A = [wWhichPokemon]
        # self.SkipFixedLengthTextEntries()
        self.BC = 0xNAME_LENGT
        # self.CopyData()  #  write new mon's nickname (from an enemy mon)
        self.A = [wCurPartySpecies]
        # 	ld [wPokedexNum], a

        # 	predef IndexToPokedex

        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = FLAG_SET
        self.HL = wPokedexOwned
        # Stack operation: push bc
        # self.FlagAction()  #  add to owned pokemon
        # Stack operation: pop bc
        self.HL = wPokedexSeen
        # self.FlagAction()  #  add to seen pokemon
        self.A = self.A & self.A
        return  #  return success
        # 

        # LABEL: _MoveMon:
        self.A = [wMoveMonType]
        self.A = self.A & self.A  #  BOX_TO_PARTY
        # Jump to z, .checkPartyMonSlots
        # Compare A with DAYCARE_TO_PARTY
        # Jump to z, .checkPartyMonSlots
        # Compare A with PARTY_TO_DAYCARE
        self.HL = wDayCareMon
        # Jump to z, .findMonDataSrc
        # 	; else it's PARTY_TO_BOX

        self.HL = wBoxCount
        self.A = [hl]
        # Compare A with MONS_PER_BOX
        # Jump to nz, .partyOrBoxNotFull
        # Jump to .boxFull
        # .checkPartyMonSlots

        self.HL = wPartyCount
        self.A = [hl]
        # Compare A with PARTY_LENGTH
        # Jump to nz, .partyOrBoxNotFull
        # .boxFull

        # 	scf

        return
        # .partyOrBoxNotFull

        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a           ; increment number of mons in party/box

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wMoveMonType]
        # Compare A with DAYCARE_TO_PARTY
        self.A = [wDayCareMon]
        # Jump to z, .copySpecies
        self.A = [wCurPartySpecies]
        # .copySpecies

        # 	ld [hli], a          ; write new mon ID

        # 	ld [hl], $ff         ; write new sentinel

        # .findMonDataDest

        self.A = [wMoveMonType]
        self.A = (self.A - 1) & 0xFF
        self.HL = wPartyMons
        self.BC = wPartyMon2 - wPartyMon1  #  $2c
        self.A = [wPartyCount]
        # Jump to nz, .addMonOffset
        # 	; if it's PARTY_TO_BOX

        self.HL = wBoxMons
        self.BC = wBoxMon2 - wBoxMon1  #  $21
        self.A = [wBoxCount]
        # .addMonOffset

        self.A = (self.A - 1) & 0xFF
        # self.AddNTimes()
        # .findMonDataSrc

        # Stack operation: push hl
        self.E = self.L
        self.D = self.H
        self.A = [wMoveMonType]
        self.A = self.A & self.A
        self.HL = wBoxMons
        self.BC = wBoxMon2 - wBoxMon1  #  $21
        # Jump to z, .addMonOffset2
        # Compare A with DAYCARE_TO_PARTY
        self.HL = wDayCareMon
        # Jump to z, .copyMonData
        self.HL = wPartyMons
        self.BC = wPartyMon2 - wPartyMon1  #  $2c
        # .addMonOffset2

        self.A = [wWhichPokemon]
        # self.AddNTimes()
        # .copyMonData

        # Stack operation: push hl
        # Stack operation: push de
        self.BC = wBoxMon2 - wBoxMon1
        # self.CopyData()
        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = [wMoveMonType]
        self.A = self.A & self.A  #  BOX_TO_PARTY
        # Jump to z, .findOTdest
        # Compare A with DAYCARE_TO_PARTY
        # Jump to z, .findOTdest
        self.BC = wBoxMon2 - wBoxMon1
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]  #  hl = Level
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a ; de = BoxLevel

        # .findOTdest

        self.A = [wMoveMonType]
        # Compare A with PARTY_TO_DAYCARE
        self.DE = wDayCareMonOT
        # Jump to z, .findOTsrc
        self.A = (self.A - 1) & 0xFF
        self.HL = wPartyMonOT
        self.A = [wPartyCount]
        # Jump to nz, .addOToffset
        self.HL = wBoxMonOT
        self.A = [wBoxCount]
        # .addOToffset

        self.A = (self.A - 1) & 0xFF
        # self.SkipFixedLengthTextEntries()
        self.D = self.H
        self.E = self.L
        # .findOTsrc

        self.HL = wBoxMonOT
        self.A = [wMoveMonType]
        self.A = self.A & self.A
        # Jump to z, .addOToffset2
        self.HL = wDayCareMonOT
        # Compare A with DAYCARE_TO_PARTY
        # Jump to z, .copyOT
        self.HL = wPartyMonOT
        # .addOToffset2

        self.A = [wWhichPokemon]
        # self.SkipFixedLengthTextEntries()
        # .copyOT

        self.BC = 0xNAME_LENGT
        # self.CopyData()
        self.A = [wMoveMonType]
        # .findNickDest

        # Compare A with PARTY_TO_DAYCARE
        self.DE = wDayCareMonName
        # Jump to z, .findNickSrc
        self.A = (self.A - 1) & 0xFF
        self.HL = wPartyMonNicks
        self.A = [wPartyCount]
        # Jump to nz, .addNickOffset
        self.HL = wBoxMonNicks
        self.A = [wBoxCount]
        # .addNickOffset

        self.A = (self.A - 1) & 0xFF
        # self.SkipFixedLengthTextEntries()
        self.D = self.H
        self.E = self.L
        # .findNickSrc

        self.HL = wBoxMonNicks
        self.A = [wMoveMonType]
        self.A = self.A & self.A
        # Jump to z, .addNickOffset2
        self.HL = wDayCareMonName
        # Compare A with DAYCARE_TO_PARTY
        # Jump to z, .copyNick
        self.HL = wPartyMonNicks
        # .addNickOffset2

        self.A = [wWhichPokemon]
        # self.SkipFixedLengthTextEntries()
        # .copyNick

        self.BC = 0xNAME_LENGT
        # self.CopyData()
        # Stack operation: pop hl
        self.A = [wMoveMonType]
        # Compare A with PARTY_TO_BOX
        # Jump to z, .done
        # Compare A with PARTY_TO_DAYCARE
        # Jump to z, .done
        # Stack operation: push hl
        # 	srl a

        # 	add $2

        # 	ld [wMonDataLocation], a

        # self.LoadMonData()
        # 	farcall CalcLevelFromExperience

        self.A = self.D
        # 	ld [wCurEnemyLevel], a

        # Stack operation: pop hl
        self.BC = wBoxMon2 - wBoxMon1
        self.HL = (self.HL + BC) & 0xFF
        # 	ld [hli], a

        self.D = self.H
        self.E = self.L
        self.BC = -18
        self.HL = (self.HL + BC) & 0xFF
        self.B = 0x1
        # self.CalcStats()
        # .done

        self.A = self.A & self.A
        return

