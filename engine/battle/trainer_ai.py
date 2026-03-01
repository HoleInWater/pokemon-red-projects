class Z80_engine_battle_trainer_ai:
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
        # ; creates a set of moves that may be used and returns its address in hl

        # ; unused slots are filled with 0, all used slots may be chosen with equal probability

        # LABEL: AIEnemyTrainerChooseMoves
        self.A = 0xa
        self.HL = wBuffer  #  init temporary move selection array. Only the moves with the lowest numbers are chosen in the end
        # 	ld [hli], a   ; move 1

        # 	ld [hli], a   ; move 2

        # 	ld [hli], a   ; move 3

        # 	ld [hl], a    ; move 4

        self.A = [wEnemyDisabledMove]  #  forbid disabled move (if any)
        # 	swap a

        self.A = self.A & $F
        # Jump to z, .noMoveDisabled
        self.HL = wBuffer
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF  #  advance pointer to forbidden move
        # 	ld [hl], $50  ; forbid (highly discourage) disabled move

        # .noMoveDisabled

        self.HL = TrainerClassMoveChoiceModifications
        self.A = [wTrainerClass]
        self.B = self.A
        # .loopTrainerClasses

        self.B = (self.B - 1) & 0xFF
        # Jump to z, .readTrainerClassData
        # .loopTrainerClassData

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to nz, .loopTrainerClassData
        # Jump to .loopTrainerClasses
        # .readTrainerClassData

        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .useOriginalMoveSet
        # Stack operation: push hl
        # .nextMoveChoiceModification

        # Stack operation: pop hl
        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .loopFindMinimumEntries
        # Stack operation: push hl
        self.HL = AIMoveChoiceModificationFunctionPointers
        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF  #  skip to pointer
        self.A = [hli]  #  read pointer into hl
        self.H = [hl]
        self.L = self.A
        self.DE = .nextMoveChoiceModification  #  set return address
        # Stack operation: push de
        # Jump to hl  #  execute modification function
        # .loopFindMinimumEntries ; all entries will be decremented sequentially until one of them is zero

        self.HL = wBuffer  #  temp move selection array
        self.DE = wEnemyMonMoves  #  enemy moves
        self.C = NUM_MOVES
        # .loopDecrementEntries

        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        self.A = self.A & self.A
        # Jump to z, .loopFindMinimumEntries
        # 	dec [hl]

        # Jump to z, .minimumEntriesFound
        self.HL = (self.HL + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to z, .loopFindMinimumEntries
        # Jump to .loopDecrementEntries
        # .minimumEntriesFound

        self.A = self.C
        # .loopUndoPartialIteration ; undo last (partial) loop iteration

        # 	inc [hl]

        self.HL = (self.HL - 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # Compare A with NUM_MOVES + 1
        # Jump to nz, .loopUndoPartialIteration
        self.HL = wBuffer  #  temp move selection array
        self.DE = wEnemyMonMoves  #  enemy moves
        self.C = NUM_MOVES
        # .filterMinimalEntries ; all minimal entries now have value 1. All other slots will be disabled (move set to 0)

        self.A = [de]
        self.A = self.A & self.A
        # Jump to nz, .moveExisting
        # 	ld [hl], a

        # .moveExisting

        self.A = [hl]
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .slotWithMinimalValue
        self.A = 0
        # 	ld [hli], a     ; disable move slot

        # Jump to .next
        # .slotWithMinimalValue

        self.A = [de]
        # 	ld [hli], a     ; enable move slot

        # .next

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .filterMinimalEntries
        self.HL = wBuffer  #  use created temporary array as move set
        return
        # .useOriginalMoveSet

        self.HL = wEnemyMonMoves  #  use original move set
        return
        # 

        # LABEL: AIMoveChoiceModificationFunctionPointers
        # 	dw AIMoveChoiceModification1

        # 	dw AIMoveChoiceModification2

        # 	dw AIMoveChoiceModification3

        # 	dw AIMoveChoiceModification4 ; unused, does nothing

        # 

        # ; discourages moves that cause no damage but only a status ailment if player's mon already has one

        # LABEL: AIMoveChoiceModification1
        self.A = [wBattleMonStatus]
        self.A = self.A & self.A
        # 	ret z ; return if no status ailment on player's mon

        self.HL = wBuffer - 1  #  temp move selection array (-1 byte offset)
        self.DE = wEnemyMonMoves  #  enemy moves
        self.B = NUM_MOVES + 1
        # .nextMove

        self.B = (self.B - 1) & 0xFF
        # 	ret z ; processed all 4 moves

        self.HL = (self.HL + 1) & 0xFF
        self.A = [de]
        self.A = self.A & self.A
        # 	ret z ; no more moves in move set

        self.DE = (self.DE + 1) & 0xFF
        # self.ReadMove()
        self.A = [wEnemyMovePower]
        self.A = self.A & self.A
        # Jump to nz, .nextMove
        self.A = [wEnemyMoveEffect]
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.HL = StatusAilmentMoveEffects
        self.DE = 1
        # self.IsInArray()
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        # Jump to nc, .nextMove
        self.A = [hl]
        # 	add $5 ; heavily discourage move

        # 	ld [hl], a

        # Jump to .nextMove
        # 

        # LABEL: StatusAilmentMoveEffects
        # 	db EFFECT_01 ; unused sleep effect

        # 	db SLEEP_EFFECT

        # 	db POISON_EFFECT

        # 	db PARALYZE_EFFECT

        # 	db -1 ; end

        # 

        # ; slightly encourage moves with specific effects.

        # ; in particular, stat-modifying moves and other move effects

        # ; that fall in-between

        # LABEL: AIMoveChoiceModification2
        self.A = [wAILayer2Encouragement]
        # Compare A with $1
        # 	ret nz

        self.HL = wBuffer - 1  #  temp move selection array (-1 byte offset)
        self.DE = wEnemyMonMoves  #  enemy moves
        self.B = NUM_MOVES + 1
        # .nextMove

        self.B = (self.B - 1) & 0xFF
        # 	ret z ; processed all 4 moves

        self.HL = (self.HL + 1) & 0xFF
        self.A = [de]
        self.A = self.A & self.A
        # 	ret z ; no more moves in move set

        self.DE = (self.DE + 1) & 0xFF
        # self.ReadMove()
        self.A = [wEnemyMoveEffect]
        # Compare A with ATTACK_UP1_EFFECT
        # Jump to c, .nextMove
        # Compare A with BIDE_EFFECT
        # Jump to c, .preferMove
        # Compare A with ATTACK_UP2_EFFECT
        # Jump to c, .nextMove
        # Compare A with POISON_EFFECT
        # Jump to c, .preferMove
        # Jump to .nextMove
        # .preferMove

        # 	dec [hl] ; slightly encourage this move

        # Jump to .nextMove
        # 

        # ; encourages moves that are effective against the player's mon (even if non-damaging).

        # ; discourage damaging moves that are ineffective or not very effective against the player's mon,

        # ; unless there's no damaging move that deals at least neutral damage

        # LABEL: AIMoveChoiceModification3
        self.HL = wBuffer - 1  #  temp move selection array (-1 byte offset)
        self.DE = wEnemyMonMoves  #  enemy moves
        self.B = NUM_MOVES + 1
        # .nextMove

        self.B = (self.B - 1) & 0xFF
        # 	ret z ; processed all 4 moves

        self.HL = (self.HL + 1) & 0xFF
        self.A = [de]
        self.A = self.A & self.A
        # 	ret z ; no more moves in move set

        self.DE = (self.DE + 1) & 0xFF
        # self.ReadMove()
        # Stack operation: push hl
        # Stack operation: push bc
        # Stack operation: push de
        # 	callfar AIGetTypeEffectiveness

        # Stack operation: pop de
        # Stack operation: pop bc
        # Stack operation: pop hl
        self.A = [wTypeEffectiveness]
        # Compare A with $10
        # Jump to z, .nextMove
        # Jump to c, .notEffectiveMove
        # 	dec [hl] ; slightly encourage this move

        # Jump to .nextMove
        # .notEffectiveMove ; discourages non-effective moves if better moves are available

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.A = [wEnemyMoveType]
        self.D = self.A
        self.HL = wEnemyMonMoves  #  enemy moves
        self.B = NUM_MOVES + 1
        self.C = 0x0
        # .loopMoves

        self.B = (self.B - 1) & 0xFF
        # Jump to z, .done
        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .done
        # self.ReadMove()
        self.A = [wEnemyMoveEffect]
        # Compare A with SUPER_FANG_EFFECT
        # Jump to z, .betterMoveFound  #  Super Fang is considered to be a better move
        # Compare A with SPECIAL_DAMAGE_EFFECT
        # Jump to z, .betterMoveFound  #  any special damage moves are considered to be better moves
        # Compare A with FLY_EFFECT
        # Jump to z, .betterMoveFound  #  Fly is considered to be a better move
        self.A = [wEnemyMoveType]
        # Compare A with d
        # Jump to z, .loopMoves
        self.A = [wEnemyMovePower]
        self.A = self.A & self.A
        # Jump to nz, .betterMoveFound  #  damaging moves of a different type are considered to be better moves
        # Jump to .loopMoves
        # .betterMoveFound

        self.C = self.A
        # .done

        self.A = self.C
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = self.A & self.A
        # Jump to z, .nextMove
        # 	inc [hl] ; slightly discourage this move

        # Jump to .nextMove
        # LABEL: AIMoveChoiceModification4
        return
        # 

        # LABEL: ReadMove
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.A = (self.A - 1) & 0xFF
        self.HL = Moves
        self.BC = 0xMOVE_LENGT
        # self.AddNTimes()
        self.DE = wEnemyMoveNum
        # self.CopyData()
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # INCLUDE "data/trainers/move_choices.asm"

        # 

        # INCLUDE "data/trainers/pic_pointers_money.asm"

        # 

        # INCLUDE "data/trainers/names.asm"

        # 

        # INCLUDE "engine/battle/misc.asm"

        # 

        # INCLUDE "engine/battle/read_trainer_party.asm"

        # 

        # INCLUDE "data/trainers/special_moves.asm"

        # 

        # INCLUDE "data/trainers/parties.asm"

        # 

        # LABEL: TrainerAI
        self.A = self.A & self.A
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # 	ret z ; if not a trainer, we're done here

        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # 	ret z ; if in a link battle, we're done as well

        self.A = [wTrainerClass]  #  what trainer class is this?
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.B = 0
        self.HL = TrainerAIPointers
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wAICount]
        self.A = self.A & self.A
        # 	ret z ; if no AI uses left, we're done here

        self.HL = (self.HL + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # Jump to nz, .getpointer
        self.HL = (self.HL - 1) & 0xFF
        self.A = [hli]
        # 	ld [wAICount], a

        # .getpointer

        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # self.Random()
        # Jump to hl
        # 

        # INCLUDE "data/trainers/ai_pointers.asm"

        # 

        # LABEL: JugglerAI
        # Compare A with 25 percent + 1
        # 	ret nc

        # Jump to AISwitchIfEnoughMons
        # 

        # LABEL: BlackbeltAI
        # Compare A with 13 percent - 1
        # 	ret nc

        # Jump to AIUseXAttack
        # 

        # LABEL: GiovanniAI
        # Compare A with 25 percent + 1
        # 	ret nc

        # Jump to AIUseGuardSpec
        # 

        # LABEL: CooltrainerMAI
        # Compare A with 25 percent + 1
        # 	ret nc

        # Jump to AIUseXAttack
        # 

        # LABEL: CooltrainerFAI
        # 	; The intended 25% chance to consider switching will not apply.

        # 	; Uncomment the line below to fix this.

        # Compare A with 25 percent + 1
        # 	; ret nc

        self.A = 10
        # self.AICheckIfHPBelowFraction()
        # Jump to c, AIUseHyperPotion
        self.A = 5
        # self.AICheckIfHPBelowFraction()
        # 	ret nc

        # Jump to AISwitchIfEnoughMons
        # 

        # LABEL: BrockAI
        # ; if his active monster has a status condition, use a full heal

        self.A = [wEnemyMonStatus]
        self.A = self.A & self.A
        # 	ret z

        # Jump to AIUseFullHeal
        # 

        # LABEL: MistyAI
        # Compare A with 25 percent + 1
        # 	ret nc

        # Jump to AIUseXDefend
        # 

        # LABEL: LtSurgeAI
        # Compare A with 25 percent + 1
        # 	ret nc

        # Jump to AIUseXSpeed
        # 

        # LABEL: ErikaAI
        # Compare A with 50 percent + 1
        # 	ret nc

        self.A = 10
        # self.AICheckIfHPBelowFraction()
        # 	ret nc

        # Jump to AIUseSuperPotion
        # 

        # LABEL: KogaAI
        # Compare A with 25 percent + 1
        # 	ret nc

        # Jump to AIUseXAttack
        # 

        # LABEL: BlaineAI
        # Compare A with 25 percent + 1
        # 	ret nc

        # Jump to AIUseSuperPotion
        # 

        # LABEL: SabrinaAI
        # Compare A with 25 percent + 1
        # 	ret nc

        self.A = 10
        # self.AICheckIfHPBelowFraction()
        # 	ret nc

        # Jump to AIUseHyperPotion
        # 

        # LABEL: Rival2AI
        # Compare A with 13 percent - 1
        # 	ret nc

        self.A = 5
        # self.AICheckIfHPBelowFraction()
        # 	ret nc

        # Jump to AIUsePotion
        # 

        # LABEL: Rival3AI
        # Compare A with 13 percent - 1
        # 	ret nc

        self.A = 5
        # self.AICheckIfHPBelowFraction()
        # 	ret nc

        # Jump to AIUseFullRestore
        # 

        # LABEL: LoreleiAI
        # Compare A with 50 percent + 1
        # 	ret nc

        self.A = 5
        # self.AICheckIfHPBelowFraction()
        # 	ret nc

        # Jump to AIUseSuperPotion
        # 

        # LABEL: BrunoAI
        # Compare A with 25 percent + 1
        # 	ret nc

        # Jump to AIUseXDefend
        # 

        # LABEL: AgathaAI
        # Compare A with 8 percent
        # Jump to c, AISwitchIfEnoughMons
        # Compare A with 50 percent + 1
        # 	ret nc

        self.A = 4
        # self.AICheckIfHPBelowFraction()
        # 	ret nc

        # Jump to AIUseSuperPotion
        # 

        # LABEL: LanceAI
        # Compare A with 50 percent + 1
        # 	ret nc

        self.A = 5
        # self.AICheckIfHPBelowFraction()
        # 	ret nc

        # Jump to AIUseHyperPotion
        # 

        # LABEL: GenericAI
        self.A = self.A & self.A  #  clear carry
        return
        # 

        # ; end of individual trainer AI routines

        # 

        # LABEL: DecrementAICount
        self.HL = wAICount
        # 	dec [hl]

        # 	scf

        return
        # 

        # LABEL: AIPlayRestoringSFX
        self.A = SFX_HEAL_AILMENT
        # Jump to PlaySoundWaitForCurrent
        # 

        # LABEL: AIUseFullRestore
        # self.AICureStatus()
        self.A = FULL_RESTORE
        # 	ld [wAIItem], a

        self.DE = wHPBarOldHP
        self.HL = wEnemyMonHP + 1
        self.A = [hld]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hl]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.HL = wEnemyMonMaxHP + 1
        self.A = [hld]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [wHPBarMaxHP], a

        # 	ld [wEnemyMonHP + 1], a

        self.A = [hl]
        # 	ld [de], a

        # 	ld [wHPBarMaxHP+1], a

        # 	ld [wEnemyMonHP], a

        # Jump to AIPrintItemUseAndUpdateHPBar
        # 

        # LABEL: AIUsePotion
        # ; enemy trainer heals his monster with a potion

        self.A = POTION
        self.B = 20
        # Jump to AIRecoverHP
        # 

        # LABEL: AIUseSuperPotion
        # ; enemy trainer heals his monster with a super potion

        self.A = SUPER_POTION
        self.B = 50
        # Jump to AIRecoverHP
        # 

        # LABEL: AIUseHyperPotion
        # ; enemy trainer heals his monster with a hyper potion

        self.A = HYPER_POTION
        self.B = 200
        # 	; fallthrough

        # 

        # LABEL: AIRecoverHP
        # ; heal b HP and print "trainer used $(a) on pokemon!"

        # 	ld [wAIItem], a

        self.HL = wEnemyMonHP + 1
        self.A = [hl]
        # 	ld [wHPBarOldHP], a

        # 	add b

        # 	ld [hld], a

        # 	ld [wHPBarNewHP], a

        self.A = [hl]
        # 	ld [wHPBarOldHP+1], a

        # 	ld [wHPBarNewHP+1], a

        # Jump to nc, .next
        self.A = (self.A + 1) & 0xFF
        # 	ld [hl], a

        # 	ld [wHPBarNewHP+1], a

        # .next

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hld]
        self.B = self.A
        self.DE = wEnemyMonMaxHP + 1
        self.A = [de]
        self.DE = (self.DE - 1) & 0xFF
        # 	ld [wHPBarMaxHP], a

        self.A = (self.A - self.B) & 0xFF
        self.A = [hli]
        self.B = self.A
        self.A = [de]
        # 	ld [wHPBarMaxHP+1], a

        # 	sbc b

        # Jump to nc, AIPrintItemUseAndUpdateHPBar
        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.DE = (self.DE - 1) & 0xFF
        # 	ld [hld], a

        # 	ld [wHPBarNewHP], a

        self.A = [de]
        # 	ld [hl], a

        # 	ld [wHPBarNewHP+1], a

        # 	; fallthrough

        # 

        # LABEL: AIPrintItemUseAndUpdateHPBar
        # self.AIPrintItemUse_()
        # 	hlcoord 2, 2

        self.A = 0
        # 	ld [wHPBarType], a

        # 	predef UpdateHPBar2

        # Jump to DecrementAICount
        # 

        # LABEL: AISwitchIfEnoughMons
        # ; enemy trainer switches if there are 2 or more unfainted mons in party

        self.A = [wEnemyPartyCount]
        self.C = self.A
        self.HL = wEnemyMon1HP
        # 

        self.D = 0  #  keep count of unfainted monsters
        # 

        # 	; count how many monsters haven't fainted yet

        # .loop

        self.A = [hli]
        self.B = self.A
        self.A = [hld]
        self.A = self.A | self.B
        # Jump to z, .Fainted  #  has monster fainted?
        self.D = (self.D + 1) & 0xFF
        # .Fainted

        # Stack operation: push bc
        self.BC = wEnemyMon2 - wEnemyMon1
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        # 

        self.A = self.D  #  how many available monsters are there?
        # Compare A with 2  #  don't bother if only 1
        # Jump to nc, SwitchEnemyMon
        self.A = self.A & self.A
        return
        # 

        # LABEL: SwitchEnemyMon
        # 

        # ; prepare to withdraw the active monster: copy hp, number, and status to roster

        # 

        self.A = [wEnemyMonPartyPos]
        self.HL = wEnemyMon1HP
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.D = self.H
        self.E = self.L
        self.HL = wEnemyMonHP
        self.BC = 4
        # self.CopyData()
        # 

        self.HL = AIBattleWithdrawText
        # self.PrintText()
        # 

        # 	; This wFirstMonsNotOutYet variable is abused to prevent the player from

        # 	; switching in a new mon in response to this switch.

        self.A = 1
        # 	ld [wFirstMonsNotOutYet], a

        # 	callfar EnemySendOut

        self.A = 0
        # 	ld [wFirstMonsNotOutYet], a

        # 

        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # 	ret z

        # 	scf

        return
        # 

        # LABEL: AIBattleWithdrawText
        # 	text_far _AIBattleWithdrawText

        # 	text_end

        # 

        # LABEL: AIUseFullHeal
        # self.AIPlayRestoringSFX()
        # self.AICureStatus()
        self.A = FULL_HEAL
        # Jump to AIPrintItemUse
        # 

        # LABEL: AICureStatus
        # ; cures the status of enemy's active pokemon

        self.A = [wEnemyMonPartyPos]
        self.HL = wEnemyMon1Status
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.A = 0
        # 	ld [hl], a ; clear status in enemy team roster

        # 	ld [wEnemyMonStatus], a ; clear status of active enemy

        self.HL = wEnemyBattleStatus3
        # 	res BADLY_POISONED, [hl]

        return
        # 

        # LABEL: AIUseXAccuracy
        # self.AIPlayRestoringSFX()
        self.HL = wEnemyBattleStatus2
        # 	set USING_X_ACCURACY, [hl]

        self.A = X_ACCURACY
        # Jump to AIPrintItemUse
        # 

        # LABEL: AIUseGuardSpec
        # self.AIPlayRestoringSFX()
        self.HL = wEnemyBattleStatus2
        # 	set PROTECTED_BY_MIST, [hl]

        self.A = GUARD_SPEC
        # Jump to AIPrintItemUse
        # 

        # LABEL: AIUseDireHit
        # self.AIPlayRestoringSFX()
        self.HL = wEnemyBattleStatus2
        # 	set GETTING_PUMPED, [hl]

        self.A = DIRE_HIT
        # Jump to AIPrintItemUse
        # 

        # LABEL: AICheckIfHPBelowFraction
        # ; return carry if enemy trainer's current HP is below 1 / a of the maximum

        # 	ldh [hDivisor], a

        self.HL = wEnemyMonMaxHP
        self.A = [hli]
        # 	ldh [hDividend], a

        self.A = [hl]
        # 	ldh [hDividend + 1], a

        self.B = 2
        # self.Divide()
        # 	ldh a, [hQuotient + 3]

        self.C = self.A
        # 	ldh a, [hQuotient + 2]

        self.B = self.A
        self.HL = wEnemyMonHP + 1
        self.A = [hld]
        self.E = self.A
        self.A = [hl]
        self.D = self.A
        self.A = self.D
        self.A = (self.A - self.B) & 0xFF
        # 	ret nz

        self.A = self.E
        self.A = (self.A - self.C) & 0xFF
        return
        # 

        # LABEL: AIUseXAttack
        self.B = ATTACK_UP1_EFFECT
        self.A = X_ATTACK
        # Jump to AIIncreaseStat
        # 

        # LABEL: AIUseXDefend
        self.B = DEFENSE_UP1_EFFECT
        self.A = X_DEFEND
        # Jump to AIIncreaseStat
        # 

        # LABEL: AIUseXSpeed
        self.B = SPEED_UP1_EFFECT
        self.A = X_SPEED
        # Jump to AIIncreaseStat
        # 

        # LABEL: AIUseXSpecial
        self.B = SPECIAL_UP1_EFFECT
        self.A = X_SPECIAL
        # 	; fallthrough

        # 

        # LABEL: AIIncreaseStat
        # 	ld [wAIItem], a

        # Stack operation: push bc
        # self.AIPrintItemUse_()
        # Stack operation: pop bc
        self.HL = wEnemyMoveEffect
        self.A = [hld]
        # Stack operation: push af
        self.A = [hl]
        # Stack operation: push af
        # Stack operation: push hl
        self.A = XSTATITEM_DUPLICATE_ANIM
        # 	ld [hli], a

        # 	ld [hl], b

        # 	callfar StatModifierUpEffect

        # Stack operation: pop hl
        # Stack operation: pop af
        # 	ld [hli], a

        # Stack operation: pop af
        # 	ld [hl], a

        # Jump to DecrementAICount
        # 

        # LABEL: AIPrintItemUse
        # 	ld [wAIItem], a

        # self.AIPrintItemUse_()
        # Jump to DecrementAICount
        # 

        # LABEL: AIPrintItemUse_
        # ; print "x used [wAIItem] on z!"

        self.A = [wAIItem]
        # 	ld [wNamedObjectIndex], a

        # self.GetItemName()
        self.HL = AIBattleUseItemText
        # Jump to PrintText
        # 

        # LABEL: AIBattleUseItemText
        # 	text_far _AIBattleUseItemText

        # 	text_end


