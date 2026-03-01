class Z80_engine_pokemon_evos_moves:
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
        # ; try to evolve the mon in [wWhichPokemon]

        # LABEL: TryEvolvingMon
        self.HL = wCanEvolveFlags
        self.A = 0
        # 	ld [hl], a

        self.A = [wWhichPokemon]
        self.C = self.A
        self.B = FLAG_SET
        # self.Evolution_FlagAction()
        # 

        # ; this is only called after battle

        # ; it is supposed to do level up evolutions, though there is a bug that allows item evolutions to occur

        # LABEL: EvolutionAfterBattle
        # 	ldh a, [hTileAnimations]

        # Stack operation: push af
        self.A = 0
        # 	ld [wEvolutionOccurred], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [wWhichPokemon], a

        # Stack operation: push hl
        # Stack operation: push bc
        # Stack operation: push de
        self.HL = wPartyCount
        # Stack operation: push hl
        # 

        # LABEL: Evolution_PartyMonLoop
        self.HL = wWhichPokemon
        # 	inc [hl]

        # Stack operation: pop hl
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # Compare A with $ff  #  have we reached the end of the party?
        # Jump to z, .done
        # 	ld [wEvoOldSpecies], a

        # Stack operation: push hl
        self.A = [wWhichPokemon]
        self.C = self.A
        self.HL = wCanEvolveFlags
        self.B = FLAG_TEST
        # self.Evolution_FlagAction()
        self.A = self.C
        self.A = self.A & self.A  #  is the mon's bit set?
        # Jump to z, Evolution_PartyMonLoop  #  if not, go to the next mon
        self.A = [wEvoOldSpecies]
        self.A = (self.A - 1) & 0xFF
        self.B = 0
        self.HL = EvosMovesPointerTable
        # 	add a

        # 	rl b

        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Stack operation: push hl
        self.A = [wCurPartySpecies]
        # Stack operation: push af
        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # self.LoadMonData()
        # Stack operation: pop af
        # 	ld [wCurPartySpecies], a

        # Stack operation: pop hl
        # 

        # .evoEntryLoop ; loop over evolution entries

        self.A = [hli]
        self.A = self.A & self.A  #  have we reached the end of the evolution data?
        # Jump to z, Evolution_PartyMonLoop
        self.B = self.A  #  evolution type
        # Compare A with EVOLVE_TRADE
        # Jump to z, .checkTradeEvo
        # ; not trade evolution

        self.A = [wLinkState]
        # Compare A with LINK_STATE_TRADING
        # Jump to z, Evolution_PartyMonLoop  #  if trading, go the next mon
        self.A = self.B
        # Compare A with EVOLVE_ITEM
        # Jump to z, .checkItemEvo
        self.A = [wForceEvolution]
        self.A = self.A & self.A
        # Jump to nz, Evolution_PartyMonLoop
        self.A = self.B
        # Compare A with EVOLVE_LEVEL
        # Jump to z, .checkLevel
        # .checkTradeEvo

        self.A = [wLinkState]
        # Compare A with LINK_STATE_TRADING
        # Jump to nz, .nextEvoEntry1  #  if not trading, go to the next evolution entry
        self.A = [hli]  #  level requirement
        self.B = self.A
        self.A = [wLoadedMonLevel]
        # Compare A with b  #  is the mon's level greater than the evolution requirement?
        # Jump to c, Evolution_PartyMonLoop  #  if so, go the next mon
        # Jump to .doEvolution
        # .checkItemEvo

        self.A = [hli]
        # 	; Bug: Wild encounters can cause stone evolutions without

        # 	; having any stones available. This was fixed in Yellow.

        self.B = self.A  #  evolution item
        self.A = [wCurItem]  #  same as [wCurPartySpecies]
        # Compare A with b  #  was the evolution item in this entry used?
        # Jump to nz, .nextEvoEntry1  #  if not, go to the next evolution entry
        # .checkLevel

        self.A = [hli]  #  level requirement
        self.B = self.A
        self.A = [wLoadedMonLevel]
        # Compare A with b  #  is the mon's level greater than the evolution requirement?
        # Jump to c, .nextEvoEntry2  #  if so, go the next evolution entry
        # .doEvolution

        # 	ld [wCurEnemyLevel], a

        self.A = 1
        # 	ld [wEvolutionOccurred], a

        # Stack operation: push hl
        self.A = [hl]
        # 	ld [wEvoNewSpecies], a

        self.A = [wWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        # self.CopyToStringBuffer()
        self.HL = IsEvolvingText
        # self.PrintText()
        self.C = 50
        # self.DelayFrames()
        self.A = 0
        # 	ldh [hAutoBGTransferEnabled], a

        # 	hlcoord 0, 0

        # 	lb bc, 12, 20

        # self.ClearScreenArea()
        self.A = 0x1
        # 	ldh [hAutoBGTransferEnabled], a

        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a

        # self.ClearSprites()
        # 	callfar EvolveMon

        # Jump to c, CancelledEvolution
        self.HL = EvolvedText
        # self.PrintText()
        # Stack operation: pop hl
        self.A = [hl]
        # 	ld [wCurSpecies], a

        # 	ld [wLoadedMonSpecies], a

        # 	ld [wEvoNewSpecies], a

        self.A = MONSTER_NAME
        # 	ld [wNameListType], a

        self.A = BANK(TrainerNames)  #  bank is not used for monster names
        # 	ld [wPredefBank], a

        # self.GetName()
        # Stack operation: push hl
        self.HL = IntoText
        # self.PrintText_NoCreatingTextBox()
        self.A = SFX_GET_ITEM_2
        # self.PlaySoundWaitForCurrent()
        # self.WaitForSoundToFinish()
        self.C = 40
        # self.DelayFrames()
        # self.ClearScreen()
        # self.RenameEvolvedMon()
        self.A = [wPokedexNum]
        # Stack operation: push af
        self.A = [wCurSpecies]
        # 	ld [wPokedexNum], a

        # 	predef IndexToPokedex

        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.HL = BaseStats
        self.BC = BASE_DATA_SIZE
        # self.AddNTimes()
        self.DE = wMonHeader
        # self.CopyData()
        self.A = [wCurSpecies]
        # 	ld [wMonHIndex], a

        # Stack operation: pop af
        # 	ld [wPokedexNum], a

        self.HL = wLoadedMonHPExp - 1
        self.DE = wLoadedMonStats
        self.B = 0x1
        # self.CalcStats()
        self.A = [wWhichPokemon]
        self.HL = wPartyMon1
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.E = self.L
        self.D = self.H
        # Stack operation: push hl
        # Stack operation: push bc
        self.BC = wPartyMon1MaxHP - wPartyMon1
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.B = self.A
        self.C = [hl]
        self.HL = wLoadedMonMaxHP + 1
        self.A = [hld]
        self.A = (self.A - self.C) & 0xFF
        self.C = self.A
        self.A = [hl]
        # 	sbc b

        self.B = self.A
        self.HL = wLoadedMonHP + 1
        self.A = [hl]
        # 	add c

        # 	ld [hld], a

        self.A = [hl]
        # 	adc b

        # 	ld [hl], a

        self.HL = (self.HL - 1) & 0xFF
        # Stack operation: pop bc
        # self.CopyData()
        self.A = [wCurSpecies]
        # 	ld [wPokedexNum], a

        self.A = 0
        # 	ld [wMonDataLocation], a

        # self.LearnMoveFromLevelUp()
        # Stack operation: pop hl
        # 	predef SetPartyMonTypes

        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # self.z, Evolution_ReloadTilesetTilePatterns()
        # 	predef IndexToPokedex

        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = FLAG_SET
        self.HL = wPokedexOwned
        # Stack operation: push bc
        # self.Evolution_FlagAction()
        # Stack operation: pop bc
        self.HL = wPokedexSeen
        # self.Evolution_FlagAction()
        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = [wLoadedMonSpecies]
        # 	ld [hl], a

        # Stack operation: push hl
        self.L = self.E
        self.H = self.D
        # Jump to .nextEvoEntry2
        # 

        # .nextEvoEntry1

        self.HL = (self.HL + 1) & 0xFF
        # 

        # .nextEvoEntry2

        self.HL = (self.HL + 1) & 0xFF
        # Jump to .evoEntryLoop
        # 

        # .done

        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ldh [hTileAnimations], a

        self.A = [wLinkState]
        # Compare A with LINK_STATE_TRADING
        # 	ret z

        self.A = [wIsInBattle]
        self.A = self.A & self.A
        # 	ret nz

        self.A = [wEvolutionOccurred]
        self.A = self.A & self.A
        # self.nz, PlayDefaultMusic()
        return
        # 

        # LABEL: RenameEvolvedMon
        # ; Renames the mon to its new, evolved form's standard name unless it had a

        # ; nickname, in which case the nickname is kept.

        # 	ASSERT wCurSpecies == wNameListIndex ; save+restore wCurSpecies while using wNameListIndex

        self.A = [wCurSpecies]
        # Stack operation: push af
        self.A = [wMonHIndex]
        # 	ld [wNameListIndex], a

        # self.GetName()
        # Stack operation: pop af
        # 	ld [wCurSpecies], a

        self.HL = wNameBuffer
        self.DE = wStringBuffer
        # .compareNamesLoop

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # Compare A with [hl]
        self.HL = (self.HL + 1) & 0xFF
        # 	ret nz

        # Compare A with "@"
        # Jump to nz, .compareNamesLoop
        self.A = [wWhichPokemon]
        self.BC = 0xNAME_LENGT
        self.HL = wPartyMonNicks
        # self.AddNTimes()
        # Stack operation: push hl
        # self.GetName()
        self.HL = wNameBuffer
        # Stack operation: pop de
        # Jump to CopyData
        # 

        # LABEL: CancelledEvolution
        self.HL = StoppedEvolvingText
        # self.PrintText()
        # self.ClearScreen()
        # Stack operation: pop hl
        # self.Evolution_ReloadTilesetTilePatterns()
        # Jump to Evolution_PartyMonLoop
        # 

        # LABEL: EvolvedText
        # 	text_far _EvolvedText

        # 	text_end

        # 

        # LABEL: IntoText
        # 	text_far _IntoText

        # 	text_end

        # 

        # LABEL: StoppedEvolvingText
        # 	text_far _StoppedEvolvingText

        # 	text_end

        # 

        # LABEL: IsEvolvingText
        # 	text_far _IsEvolvingText

        # 	text_end

        # 

        # LABEL: Evolution_ReloadTilesetTilePatterns
        self.A = [wLinkState]
        # Compare A with LINK_STATE_TRADING
        # 	ret z

        # Jump to ReloadTilesetTilePatterns
        # 

        # LABEL: LearnMoveFromLevelUp
        self.HL = EvosMovesPointerTable
        self.A = [wPokedexNum]  #  species
        # 	ld [wCurPartySpecies], a

        self.A = (self.A - 1) & 0xFF
        self.BC = 0
        self.HL = EvosMovesPointerTable
        # 	add a

        # 	rl b

        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # .skipEvolutionDataLoop ; loop to skip past the evolution data, which comes before the move data

        self.A = [hli]
        self.A = self.A & self.A  #  have we reached the end of the evolution data?
        # Jump to nz, .skipEvolutionDataLoop  #  if not, jump back up
        # .learnSetLoop ; loop over the learn set until we reach a move that is learnt at the current level or the end of the list

        self.A = [hli]
        self.A = self.A & self.A  #  have we reached the end of the learn set?
        # Jump to z, .done  #  if we've reached the end of the learn set, jump
        self.B = self.A  #  level the move is learnt at
        self.A = [wCurEnemyLevel]
        # Compare A with b  #  is the move learnt at the mon's current level?
        self.A = [hli]  #  move ID
        # Jump to nz, .learnSetLoop
        self.D = self.A  #  ID of move to learn
        self.A = [wMonDataLocation]
        self.A = self.A & self.A
        # Jump to nz, .next
        # ; If [wMonDataLocation] is 0 (PLAYER_PARTY_DATA), get the address of the mon's

        # ; current moves in party data. Every call to this function sets

        # ; [wMonDataLocation] to 0 because other data locations are not supported.

        # ; If it is not 0, this function will not work properly.

        self.HL = wPartyMon1Moves
        self.A = [wWhichPokemon]
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        # .next

        self.B = NUM_MOVES
        # .checkCurrentMovesLoop ; check if the move to learn is already known

        self.A = [hli]
        # Compare A with d
        # Jump to z, .done  #  if already known, jump
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .checkCurrentMovesLoop
        self.A = self.D
        # 	ld [wMoveNum], a

        # 	ld [wNamedObjectIndex], a

        # self.GetMoveName()
        # self.CopyToStringBuffer()
        # 	predef LearnMove

        # .done

        self.A = [wCurPartySpecies]
        # 	ld [wPokedexNum], a

        return
        # 

        # ; writes the moves a mon has at level [wCurEnemyLevel] to [de]

        # ; move slots are being filled up sequentially and shifted if all slots are full

        # LABEL: WriteMonMoves
        # self.GetPredefRegisters()
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.HL = EvosMovesPointerTable
        self.B = 0
        self.A = [wCurPartySpecies]
        self.A = (self.A - 1) & 0xFF
        # 	add a

        # 	rl b

        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # .skipEvoEntriesLoop

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to nz, .skipEvoEntriesLoop
        # Jump to .firstMove
        # .nextMove

        # Stack operation: pop de
        # .nextMove2

        self.HL = (self.HL + 1) & 0xFF
        # .firstMove

        self.A = [hli]  #  read level of next move in learnset
        self.A = self.A & self.A
        # Jump to z, .done  #  end of list
        self.B = self.A
        self.A = [wCurEnemyLevel]
        # Compare A with b
        # Jump to c, .done  #  mon level < move level (assumption: learnset is sorted by level)
        self.A = [wLearningMovesFromDayCare]
        self.A = self.A & self.A
        # Jump to z, .skipMinLevelCheck
        self.A = [wDayCareStartLevel]
        # Compare A with b
        # Jump to nc, .nextMove2  #  min level >= move level
        # 

        # .skipMinLevelCheck

        # 

        # ; check if the move is already known

        # Stack operation: push de
        self.C = NUM_MOVES
        # .alreadyKnowsCheckLoop

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # Compare A with [hl]
        # Jump to z, .nextMove
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .alreadyKnowsCheckLoop
        # 

        # ; try to find an empty move slot

        # Stack operation: pop de
        # Stack operation: push de
        self.C = NUM_MOVES
        # .findEmptySlotLoop

        self.A = [de]
        self.A = self.A & self.A
        # Jump to z, .writeMoveToSlot2
        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .findEmptySlotLoop
        # 

        # ; no empty move slots found

        # Stack operation: pop de
        # Stack operation: push de
        # Stack operation: push hl
        self.H = self.D
        self.L = self.E
        # self.WriteMonMoves_ShiftMoveData()  #  shift all moves one up (deleting move 1)
        self.A = [wLearningMovesFromDayCare]
        self.A = self.A & self.A
        # Jump to z, .writeMoveToSlot
        # 

        # ; shift PP as well if learning moves from day care

        # Stack operation: push de
        self.BC = wPartyMon1PP - (wPartyMon1Moves + 3)
        self.HL = (self.HL + BC) & 0xFF
        self.D = self.H
        self.E = self.L
        # self.WriteMonMoves_ShiftMoveData()  #  shift all move PP data one up
        # Stack operation: pop de
        # 

        # .writeMoveToSlot

        # Stack operation: pop hl
        # .writeMoveToSlot2

        self.A = [hl]
        # 	ld [de], a

        self.A = [wLearningMovesFromDayCare]
        self.A = self.A & self.A
        # Jump to z, .nextMove
        # 

        # ; write move PP value if learning moves from day care

        # Stack operation: push hl
        self.A = [hl]
        self.HL = wPartyMon1PP - wPartyMon1Moves
        self.HL = (self.HL + DE) & 0xFF
        # Stack operation: push hl
        self.A = (self.A - 1) & 0xFF
        self.HL = Moves
        self.BC = 0xMOVE_LENGT
        # self.AddNTimes()
        self.DE = wBuffer
        self.A = BANK(Moves)
        # self.FarCopyData()
        self.A = [wBuffer + 5]
        # Stack operation: pop hl
        # 	ld [hl], a

        # Stack operation: pop hl
        # Jump to .nextMove
        # 

        # .done

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # ; shifts all move data one up (freeing 4th move slot)

        # LABEL: WriteMonMoves_ShiftMoveData
        self.C = NUM_MOVES - 1
        # .loop

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: Evolution_FlagAction
        # 	predef_jump FlagActionPredef

        # 

        # INCLUDE "data/pokemon/evos_moves.asm"


