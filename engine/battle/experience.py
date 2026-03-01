class Z80_engine_battle_experience:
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
        # LABEL: GainExperience
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # 	ret z ; return if link battle

        # self.DivideExpDataByNumMonsGainingExp()
        self.HL = wPartyMon1
        self.A = 0
        # 	ld [wWhichPokemon], a

        # .partyMonLoop ; loop over each mon and add gained exp

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hli]
        self.A = self.A | [HL]  #  is mon's HP 0?
        # Jump to z, .nextMon  #  if so, go to next mon
        # Stack operation: push hl
        self.HL = wPartyGainExpFlags
        self.A = [wWhichPokemon]
        self.C = self.A
        self.B = FLAG_TEST
        # 	predef FlagActionPredef

        self.A = self.C
        self.A = self.A & self.A  #  is mon's gain exp flag set?
        # Stack operation: pop hl
        # Jump to z, .nextMon  #  if mon's gain exp flag not set, go to next mon
        self.DE = (wPartyMon1HPExp + 1) - (wPartyMon1HP + 1)
        self.HL = (self.HL + DE) & 0xFF
        self.D = self.H
        self.E = self.L
        self.HL = wEnemyMonBaseStats
        self.C = NUM_STATS
        # .gainStatExpLoop

        self.A = [hli]
        self.B = self.A  #  enemy mon base stat
        self.A = [de]  #  stat exp
        # 	add b ; add enemy mon base state to stat exp

        # 	ld [de], a

        # Jump to nc, .nextBaseStat
        # ; if there was a carry, increment the upper byte

        self.DE = (self.DE - 1) & 0xFF
        self.A = [de]
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .maxStatExp  #  jump if the value overflowed
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Jump to .nextBaseStat
        # .maxStatExp ; if the upper byte also overflowed, then we have hit the max stat exp

        self.A = 0xff
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        # .nextBaseStat

        self.C = (self.C - 1) & 0xFF
        # Jump to z, .statExpDone
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        # Jump to .gainStatExpLoop
        # .statExpDone

        self.A = 0
        # 	ldh [hMultiplicand], a

        # 	ldh [hMultiplicand + 1], a

        self.A = [wEnemyMonBaseExp]
        # 	ldh [hMultiplicand + 2], a

        self.A = [wEnemyMonLevel]
        # 	ldh [hMultiplier], a

        # self.Multiply()
        self.A = 7
        # 	ldh [hDivisor], a

        self.B = 4
        # self.Divide()
        self.HL = wPartyMon1OTID - (wPartyMon1DVs - 1)
        self.HL = (self.HL + DE) & 0xFF
        self.B = [hl]  #  party mon OTID
        self.HL = (self.HL + 1) & 0xFF
        self.A = [wPlayerID]
        # Compare A with b
        # Jump to nz, .tradedMon
        self.B = [hl]
        self.A = [wPlayerID + 1]
        # Compare A with b
        self.A = 0
        # Jump to z, .next
        # .tradedMon

        # self.BoostExp()  #  traded mon exp boost
        self.A = 1
        # .next

        # 	ld [wGainBoostedExp], a

        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF  #  is it a trainer battle?
        # self.nz, BoostExp()  #  if so, boost exp
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # ; add the gained exp to the party mon's exp

        self.B = [hl]
        # 	ldh a, [hQuotient + 3]

        # 	ld [wExpAmountGained + 1], a

        # 	add b

        # 	ld [hld], a

        self.B = [hl]
        # 	ldh a, [hQuotient + 2]

        # 	ld [wExpAmountGained], a

        # 	adc b

        # 	ld [hl], a

        # Jump to nc, .noCarry
        self.HL = (self.HL - 1) & 0xFF
        # 	inc [hl]

        self.HL = (self.HL + 1) & 0xFF
        # .noCarry

        # ; calculate exp for the mon at max level, and cap the exp at that value

        self.HL = (self.HL + 1) & 0xFF
        # Stack operation: push hl
        self.A = [wWhichPokemon]
        self.C = self.A
        self.B = 0
        self.HL = wPartySpecies
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wCurSpecies], a

        # self.GetMonHeader()
        self.D = MAX_LEVEL
        # 	callfar CalcExperience ; get max exp

        # ; compare max exp with current exp

        # 	ldh a, [hExperience]

        self.B = self.A
        # 	ldh a, [hExperience + 1]

        self.C = self.A
        # 	ldh a, [hExperience + 2]

        self.D = self.A
        # Stack operation: pop hl
        self.A = [hld]
        self.A = (self.A - self.D) & 0xFF
        self.A = [hld]
        # 	sbc c

        self.A = [hl]
        # 	sbc b

        # Jump to c, .next2
        # ; the mon's exp is greater than the max exp, so overwrite it with the max exp

        self.A = self.B
        # 	ld [hli], a

        self.A = self.C
        # 	ld [hli], a

        self.A = self.D
        # 	ld [hld], a

        self.HL = (self.HL - 1) & 0xFF
        # .next2

        # Stack operation: push hl
        self.A = [wWhichPokemon]
        self.HL = wPartyMonNicks
        # self.GetPartyMonName()
        self.HL = GainedText
        # self.PrintText()
        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # self.LoadMonData()
        # Stack operation: pop hl
        self.BC = wPartyMon1Level - wPartyMon1Exp
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: push hl
        # 	farcall CalcLevelFromExperience

        # Stack operation: pop hl
        self.A = [hl]  #  current level
        # Compare A with d
        # Jump to z, .nextMon  #  if level didn't change, go to next mon
        self.A = [wCurEnemyLevel]
        # Stack operation: push af
        # Stack operation: push hl
        self.A = self.D
        # 	ld [wCurEnemyLevel], a

        # 	ld [hl], a

        self.BC = wPartyMon1Species - wPartyMon1Level
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # 	ld [wCurSpecies], a

        # 	ld [wPokedexNum], a

        # self.GetMonHeader()
        self.BC = (wPartyMon1MaxHP + 1) - wPartyMon1Species
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: push hl
        self.A = [hld]
        self.C = self.A
        self.B = [hl]
        # Stack operation: push bc  #  push max HP (from before levelling up)
        self.D = self.H
        self.E = self.L
        self.BC = (wPartyMon1HPExp - 1) - wPartyMon1MaxHP
        self.HL = (self.HL + BC) & 0xFF
        self.B = 0x1  #  consider stat exp when calculating stats
        # self.CalcStats()
        # Stack operation: pop bc  #  pop max HP (from before levelling up)
        # Stack operation: pop hl
        self.A = [hld]
        self.A = (self.A - self.C) & 0xFF
        self.C = self.A
        self.A = [hl]
        # 	sbc b

        self.B = self.A  #  bc = difference between old max HP and new max HP after levelling
        self.DE = (wPartyMon1HP + 1) - wPartyMon1MaxHP
        self.HL = (self.HL + DE) & 0xFF
        # ; add to the current HP the amount of max HP gained when levelling

        self.A = [hl]  #  wPartyMon1HP + 1
        # 	add c

        # 	ld [hld], a

        self.A = [hl]  #  wPartyMon1HP + 1
        # 	adc b

        # 	ld [hl], a ; wPartyMon1HP

        self.A = [wPlayerMonNumber]
        self.B = self.A
        self.A = [wWhichPokemon]
        # Compare A with b  #  is the current mon in battle?
        # Jump to nz, .printGrewLevelText
        # ; current mon is in battle

        self.DE = wBattleMonHP
        # ; copy party mon HP to battle mon HP

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        # ; copy other stats from party mon to battle mon

        self.BC = wPartyMon1Level - (wPartyMon1HP + 1)
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: push hl
        self.DE = wBattleMonLevel
        self.BC = 1 + NUM_STATS * 2  #  size of stats
        # self.CopyData()
        # Stack operation: pop hl
        self.A = [wPlayerBattleStatus3]
        # 	bit TRANSFORMED, a

        # Jump to nz, .recalcStatChanges
        # ; the mon is not transformed, so update the unmodified stats

        self.DE = wPlayerMonUnmodifiedLevel
        self.BC = 1 + NUM_STATS * 2
        # self.CopyData()
        # .recalcStatChanges

        self.A = 0  #  battle mon
        # 	ld [wCalculateWhoseStats], a

        # 	callfar CalculateModifiedStats

        # 	callfar ApplyBurnAndParalysisPenaltiesToPlayer

        # 	callfar ApplyBadgeStatBoosts

        # 	callfar DrawPlayerHUDAndHPBar

        # 	callfar PrintEmptyString

        # self.SaveScreenTilesToBuffer1()
        # .printGrewLevelText

        self.HL = GrewLevelText
        # self.PrintText()
        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # self.LoadMonData()
        self.D = 0x1
        # 	callfar PrintStatsBox

        # self.WaitForTextScrollButtonPress()
        # self.LoadScreenTilesFromBuffer1()
        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        self.A = [wCurSpecies]
        # 	ld [wPokedexNum], a

        # 	predef LearnMoveFromLevelUp

        self.HL = wCanEvolveFlags
        self.A = [wWhichPokemon]
        self.C = self.A
        self.B = FLAG_SET
        # 	predef FlagActionPredef

        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [wCurEnemyLevel], a

        # 

        # .nextMon

        self.A = [wPartyCount]
        self.B = self.A
        self.A = [wWhichPokemon]
        self.A = (self.A + 1) & 0xFF
        # Compare A with b
        # Jump to z, .done
        # 	ld [wWhichPokemon], a

        self.BC = wPartyMon2 - wPartyMon1
        self.HL = wPartyMon1
        # self.AddNTimes()
        # Jump to .partyMonLoop
        # .done

        self.HL = wPartyGainExpFlags
        self.A = 0
        # 	ld [hl], a ; clear gain exp flags

        self.A = [wPlayerMonNumber]
        self.C = self.A
        self.B = FLAG_SET
        # Stack operation: push bc
        # 	predef FlagActionPredef ; set the gain exp flag for the mon that is currently out

        self.HL = wPartyFoughtCurrentEnemyFlags
        self.A = 0
        # 	ld [hl], a

        # Stack operation: pop bc
        # 	predef_jump FlagActionPredef ; set the fought current enemy flag for the mon that is currently out

        # 

        # ; divide enemy base stats, catch rate, and base exp by the number of mons gaining exp

        # LABEL: DivideExpDataByNumMonsGainingExp
        self.A = [wPartyGainExpFlags]
        self.B = self.A
        self.A = 0
        self.C = 0x8
        self.D = 0x0
        # .countSetBitsLoop ; loop to count set bits in wPartyGainExpFlags

        self.A = 0
        # 	srl b

        # 	adc d

        self.D = self.A
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .countSetBitsLoop
        # Compare A with $2
        # 	ret c ; return if only one mon is gaining exp

        # 	ld [wTempByteValue], a ; store number of mons gaining exp

        self.HL = wEnemyMonBaseStats
        self.C = wEnemyMonBaseExp + 1 - wEnemyMonBaseStats
        # .divideLoop

        self.A = 0
        # 	ldh [hDividend], a

        self.A = [hl]
        # 	ldh [hDividend + 1], a

        self.A = [wTempByteValue]
        # 	ldh [hDivisor], a

        self.B = 0x2
        # self.Divide()  #  divide value by number of mons gaining exp
        # 	ldh a, [hQuotient + 3]

        # 	ld [hli], a

        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .divideLoop
        return
        # 

        # ; multiplies exp by 1.5

        # LABEL: BoostExp
        # 	ldh a, [hQuotient + 2]

        self.B = self.A
        # 	ldh a, [hQuotient + 3]

        self.C = self.A
        # 	srl b

        # 	rr c

        # 	add c

        # 	ldh [hQuotient + 3], a

        # 	ldh a, [hQuotient + 2]

        # 	adc b

        # 	ldh [hQuotient + 2], a

        return
        # 

        # LABEL: GainedText
        # 	text_far _GainedText

        # 	text_asm

        self.A = [wBoostExpByExpAll]
        self.HL = WithExpAllText
        self.A = self.A & self.A
        # 	ret nz

        self.HL = ExpPointsText
        self.A = [wGainBoostedExp]
        self.A = self.A & self.A
        # 	ret z

        self.HL = BoostedText
        return
        # 

        # LABEL: WithExpAllText
        # 	text_far _WithExpAllText

        # 	text_asm

        self.HL = ExpPointsText
        return
        # 

        # LABEL: BoostedText
        # 	text_far _BoostedText

        # 

        # LABEL: ExpPointsText
        # 	text_far _ExpPointsText

        # 	text_end

        # 

        # LABEL: GrewLevelText
        # 	text_far _GrewLevelText

        # 	sound_level_up

        # 	text_end


