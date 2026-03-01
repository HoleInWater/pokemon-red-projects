class Z80_engine_battle_effects:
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
        # LABEL: JumpMoveEffect
        # self._JumpMoveEffect()
        self.B = 0x1
        return
        # 

        # LABEL: _JumpMoveEffect
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerMoveEffect]
        # Jump to z, .next
        self.A = [wEnemyMoveEffect]
        # .next

        self.A = (self.A - 1) & 0xFF  #  subtract 1, there is no special effect for 00
        # 	add a ; x2, 16bit pointers

        self.HL = MoveEffectPointerTable
        self.B = 0
        self.C = self.A
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        # Jump to hl  #  jump to special effect handler
        # 

        # INCLUDE "data/moves/effects_pointers.asm"

        # 

        # LABEL: SleepEffect
        self.DE = wEnemyMonStatus
        self.BC = wEnemyBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .sleepEffect
        self.DE = wBattleMonStatus
        self.BC = wPlayerBattleStatus2
        # 

        # .sleepEffect

        self.A = [bc]
        # 	bit NEEDS_TO_RECHARGE, a ; does the target need to recharge? (hyper beam)

        # 	res NEEDS_TO_RECHARGE, a ; target no longer needs to recharge

        # 	ld [bc], a

        # Jump to nz, .setSleepCounter  #  if the target had to recharge, all hit tests will be skipped
        # 	                        ; including the event where the target already has another status

        self.A = [de]
        self.B = self.A
        self.A = self.A & $7
        # Jump to z, .notAlreadySleeping  #  can't affect a mon that is already asleep
        self.HL = AlreadyAsleepText
        # Jump to PrintText
        # .notAlreadySleeping

        self.A = self.B
        self.A = self.A & self.A
        # Jump to nz, .didntAffect  #  can't affect a mon that is already statused
        # Stack operation: push de
        # self.MoveHitTest()  #  apply accuracy tests
        # Stack operation: pop de
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to nz, .didntAffect
        # .setSleepCounter

        # ; set target's sleep counter to a random number between 1 and 7

        # self.BattleRandom()
        self.A = self.A & $7
        # Jump to z, .setSleepCounter
        # 	ld [de], a

        # self.PlayCurrentMoveAnimation2()
        self.HL = FellAsleepText
        # Jump to PrintText
        # .didntAffect

        # Jump to PrintDidntAffectText
        # 

        # LABEL: FellAsleepText
        # 	text_far _FellAsleepText

        # 	text_end

        # 

        # LABEL: AlreadyAsleepText
        # 	text_far _AlreadyAsleepText

        # 	text_end

        # 

        # LABEL: PoisonEffect
        self.HL = wEnemyMonStatus
        self.DE = wPlayerMoveEffect
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .poisonEffect
        self.HL = wBattleMonStatus
        self.DE = wEnemyMoveEffect
        # .poisonEffect

        # self.CheckTargetSubstitute()
        # Jump to nz, .noEffect  #  can't poison a substitute target
        self.A = [hli]
        self.B = self.A
        self.A = self.A & self.A
        # Jump to nz, .noEffect  #  miss if target is already statused
        self.A = [hli]
        # Compare A with POISON  #  can't poison a poison-type target
        # Jump to z, .noEffect
        self.A = [hld]
        # Compare A with POISON  #  can't poison a poison-type target
        # Jump to z, .noEffect
        self.A = [de]
        # Compare A with POISON_SIDE_EFFECT1
        self.B = 20 percent + 1  #  chance of poisoning
        # Jump to z, .sideEffectTest
        # Compare A with POISON_SIDE_EFFECT2
        self.B = 40 percent + 1  #  chance of poisoning
        # Jump to z, .sideEffectTest
        # Stack operation: push hl
        # Stack operation: push de
        # self.MoveHitTest()  #  apply accuracy tests
        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to nz, .didntAffect
        # Jump to .inflictPoison
        # .sideEffectTest

        # self.BattleRandom()
        # Compare A with b  #  was side effect successful?
        # 	ret nc

        # .inflictPoison

        self.HL = (self.HL - 1) & 0xFF
        # 	set PSN, [hl]

        # Stack operation: push de
        self.DE = (self.DE - 1) & 0xFF
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.B = SHAKE_SCREEN_ANIM
        self.HL = wPlayerBattleStatus3
        self.A = [de]
        self.DE = wPlayerToxicCounter
        # Jump to nz, .ok
        self.B = ENEMY_HUD_SHAKE_ANIM
        self.HL = wEnemyBattleStatus3
        self.DE = wEnemyToxicCounter
        # .ok

        # Compare A with TOXIC
        # Jump to nz, .normalPoison  #  done if move is not Toxic
        # 	set BADLY_POISONED, [hl] ; else set Toxic battstatus

        self.A = 0
        # 	ld [de], a

        self.HL = BadlyPoisonedText
        # Jump to .continue
        # .normalPoison

        self.HL = PoisonedText
        # .continue

        # Stack operation: pop de
        self.A = [de]
        # Compare A with POISON_EFFECT
        # Jump to z, .regularPoisonEffect
        self.A = self.B
        # self.PlayBattleAnimation2()
        # Jump to PrintText
        # .regularPoisonEffect

        # self.PlayCurrentMoveAnimation2()
        # Jump to PrintText
        # .noEffect

        self.A = [de]
        # Compare A with POISON_EFFECT
        # 	ret nz

        # .didntAffect

        self.C = 50
        # self.DelayFrames()
        # Jump to PrintDidntAffectText
        # 

        # LABEL: PoisonedText
        # 	text_far _PoisonedText

        # 	text_end

        # 

        # LABEL: BadlyPoisonedText
        # 	text_far _BadlyPoisonedText

        # 	text_end

        # 

        # LABEL: DrainHPEffect
        # 	jpfar DrainHPEffect_

        # 

        # LABEL: ExplodeEffect
        self.HL = wBattleMonHP
        self.DE = wPlayerBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .faintUser
        self.HL = wEnemyMonHP
        self.DE = wEnemyBattleStatus2
        # .faintUser

        self.A = 0
        # 	ld [hli], a ; set the mon's HP to 0

        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        # 	ld [hl], a ; set mon's status to 0

        self.A = [de]
        # 	res SEEDED, a ; clear mon's leech seed status

        # 	ld [de], a

        return
        # 

        # LABEL: FreezeBurnParalyzeEffect
        self.A = 0
        # 	ld [wAnimationType], a

        # self.CheckTargetSubstitute()
        # 	ret nz ; return if they have a substitute, can't effect them

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to nz, .opponentAttacker
        self.A = [wEnemyMonStatus]
        self.A = self.A & self.A
        # Jump to nz, CheckDefrost  #  can't inflict status if opponent is already statused
        self.A = [wPlayerMoveType]
        self.B = self.A
        self.A = [wEnemyMonType1]
        # Compare A with b  #  do target type 1 and move type match?
        # 	ret z  ; return if they match (an ice move can't freeze an ice-type, body slam can't paralyze a normal-type, etc.)

        self.A = [wEnemyMonType2]
        # Compare A with b  #  do target type 2 and move type match?
        # 	ret z  ; return if they match

        self.A = [wPlayerMoveEffect]
        # Compare A with PARALYZE_SIDE_EFFECT1 + 1
        self.B = 10 percent + 1
        # Jump to c, .regular_effectiveness
        # ; extra effectiveness

        self.B = 30 percent + 1
        # 	ASSERT PARALYZE_SIDE_EFFECT2 - PARALYZE_SIDE_EFFECT1 == BURN_SIDE_EFFECT2 - BURN_SIDE_EFFECT1

        # 	ASSERT PARALYZE_SIDE_EFFECT2 - PARALYZE_SIDE_EFFECT1 == FREEZE_SIDE_EFFECT2 - FREEZE_SIDE_EFFECT1

        self.A = (self.A - PARALYZE_SIDE_EFFECT2 - PARALYZE_SIDE_EFFECT1) & 0xFF  #  treat extra effective as regular from now on
        # .regular_effectiveness

        # Stack operation: push af
        # self.BattleRandom()  #  get random 8bit value for probability test
        # Compare A with b
        # Stack operation: pop bc
        # 	ret nc ; do nothing if random value is >= 1A or 4D [no status applied]

        self.A = self.B  #  what type of effect is this?
        # Compare A with BURN_SIDE_EFFECT1
        # Jump to z, .burn1
        # Compare A with FREEZE_SIDE_EFFECT1
        # Jump to z, .freeze1
        # ; .paralyze1

        self.A = 1 << PAR
        # 	ld [wEnemyMonStatus], a

        # self.QuarterSpeedDueToParalysis()  #  quarter speed of affected mon
        self.A = ENEMY_HUD_SHAKE_ANIM
        # self.PlayBattleAnimation()
        # Jump to PrintMayNotAttackText  #  print paralysis text
        # .burn1

        self.A = 1 << BRN
        # 	ld [wEnemyMonStatus], a

        # self.HalveAttackDueToBurn()  #  halve attack of affected mon
        self.A = ENEMY_HUD_SHAKE_ANIM
        # self.PlayBattleAnimation()
        self.HL = BurnedText
        # Jump to PrintText
        # .freeze1

        # self.ClearHyperBeam()  #  resets hyper beam (recharge) condition from target
        self.A = 1 << FRZ
        # 	ld [wEnemyMonStatus], a

        self.A = ENEMY_HUD_SHAKE_ANIM
        # self.PlayBattleAnimation()
        self.HL = FrozenText
        # Jump to PrintText
        # .opponentAttacker

        self.A = [wBattleMonStatus]  #  mostly same as above with addresses swapped for opponent
        self.A = self.A & self.A
        # Jump to nz, CheckDefrost
        self.A = [wEnemyMoveType]
        self.B = self.A
        self.A = [wBattleMonType1]
        # Compare A with b
        # 	ret z

        self.A = [wBattleMonType2]
        # Compare A with b
        # 	ret z

        self.A = [wEnemyMoveEffect]
        # Compare A with PARALYZE_SIDE_EFFECT1 + 1
        self.B = 10 percent + 1
        # Jump to c, .regular_effectiveness2
        # ; extra effectiveness

        self.B = 30 percent + 1
        self.A = (self.A - BURN_SIDE_EFFECT2 - BURN_SIDE_EFFECT1) & 0xFF  #  treat extra effective as regular from now on
        # .regular_effectiveness2

        # Stack operation: push af
        # self.BattleRandom()
        # Compare A with b
        # Stack operation: pop bc
        # 	ret nc

        self.A = self.B
        # Compare A with BURN_SIDE_EFFECT1
        # Jump to z, .burn2
        # Compare A with FREEZE_SIDE_EFFECT1
        # Jump to z, .freeze2
        # ; .paralyze2

        self.A = 1 << PAR
        # 	ld [wBattleMonStatus], a

        # self.QuarterSpeedDueToParalysis()
        # Jump to PrintMayNotAttackText
        # .burn2

        self.A = 1 << BRN
        # 	ld [wBattleMonStatus], a

        # self.HalveAttackDueToBurn()
        self.HL = BurnedText
        # Jump to PrintText
        # .freeze2

        # ; hyper beam bits aren't reset for opponent's side

        self.A = 1 << FRZ
        # 	ld [wBattleMonStatus], a

        self.HL = FrozenText
        # Jump to PrintText
        # 

        # LABEL: BurnedText
        # 	text_far _BurnedText

        # 	text_end

        # 

        # LABEL: FrozenText
        # 	text_far _FrozenText

        # 	text_end

        # 

        # LABEL: CheckDefrost
        # ; any fire-type move that has a chance inflict burn (all but Fire Spin) will defrost a frozen target

        self.A = self.A & 1 << FRZ  #  are they frozen?
        # 	ret z ; return if so

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to nz, .opponent
        # 	;player [attacker]

        self.A = [wPlayerMoveType]
        self.A = (self.A - FIRE) & 0xFF
        # 	ret nz ; return if type of move used isn't fire

        # 	ld [wEnemyMonStatus], a ; set opponent status to 00 ["defrost" a frozen monster]

        self.HL = wEnemyMon1Status
        self.A = [wEnemyMonPartyPos]
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        self.A = 0
        # 	ld [hl], a ; clear status in roster

        self.HL = FireDefrostedText
        # Jump to .common
        # .opponent

        self.A = [wEnemyMoveType]  #  same as above with addresses swapped
        self.A = (self.A - FIRE) & 0xFF
        # 	ret nz

        # 	ld [wBattleMonStatus], a

        self.HL = wPartyMon1Status
        self.A = [wPlayerMonNumber]
        self.BC = wPartyMon2 - wPartyMon1
        # self.AddNTimes()
        self.A = 0
        # 	ld [hl], a

        self.HL = FireDefrostedText
        # .common

        # Jump to PrintText
        # 

        # LABEL: FireDefrostedText
        # 	text_far _FireDefrostedText

        # 	text_end

        # 

        # LABEL: StatModifierUpEffect
        self.HL = wPlayerMonStatMods
        self.DE = wPlayerMoveEffect
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .statModifierUpEffect
        self.HL = wEnemyMonStatMods
        self.DE = wEnemyMoveEffect
        # .statModifierUpEffect

        self.A = [de]
        self.A = (self.A - ATTACK_UP1_EFFECT) & 0xFF
        # Compare A with EVASION_UP1_EFFECT + $3 - ATTACK_UP1_EFFECT  #  covers all +1 effects
        # Jump to c, .incrementStatMod
        self.A = (self.A - ATTACK_UP2_EFFECT - ATTACK_UP1_EFFECT) & 0xFF  #  map +2 effects to equivalent +1 effect
        # .incrementStatMod

        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.B = [hl]
        self.B = (self.B + 1) & 0xFF  #  increment corresponding stat mod
        self.A = 0xd
        # Compare A with b  #  can't raise stat past +6 ($d or 13)
        # Jump to c, PrintNothingHappenedText
        self.A = [de]
        # Compare A with ATTACK_UP1_EFFECT + $8  #  is it a +2 effect?
        # Jump to c, .ok
        self.B = (self.B + 1) & 0xFF  #  if so, increment stat mod again
        self.A = 0xd
        # Compare A with b  #  unless it's already +6
        # Jump to nc, .ok
        self.B = self.A
        # .ok

        # 	ld [hl], b

        self.A = self.C
        # Compare A with $4
        # Jump to nc, UpdateStatDone  #  jump if mod affected is evasion/accuracy
        # Stack operation: push hl
        self.HL = wBattleMonAttack + 1
        self.DE = wPlayerMonUnmodifiedAttack
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .pointToStats
        self.HL = wEnemyMonAttack + 1
        self.DE = wEnemyMonUnmodifiedAttack
        # .pointToStats

        # Stack operation: push bc
        # 	sla c

        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF  #  hl = modified stat
        self.A = self.C
        # 	add e

        self.E = self.A
        # Jump to nc, .checkIf999
        self.D = (self.D + 1) & 0xFF  #  de = unmodified (original) stat
        # .checkIf999

        # Stack operation: pop bc
        # 	; check if stat is already 999

        self.A = [hld]
        self.A = (self.A - LOW(MAX_STAT_VALUE)) & 0xFF
        # Jump to nz, .recalculateStat
        self.A = [hl]
        # 	sbc HIGH(MAX_STAT_VALUE)

        # Jump to z, RestoreOriginalStatModifier
        # .recalculateStat ; recalculate affected stat

        #                  ; paralysis and burn penalties, as well as badge boosts are ignored

        # Stack operation: push hl
        # Stack operation: push bc
        self.HL = StatModifierRatios
        self.B = (self.B - 1) & 0xFF
        # 	sla b

        self.C = self.B
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.A = 0
        # 	ldh [hMultiplicand], a

        self.A = [de]
        # 	ldh [hMultiplicand + 1], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ldh [hMultiplicand + 2], a

        self.A = [hli]
        # 	ldh [hMultiplier], a

        # self.Multiply()
        self.A = [hl]
        # 	ldh [hDivisor], a

        self.B = 0x4
        # self.Divide()
        # Stack operation: pop hl
        # ; cap at MAX_STAT_VALUE (999)

        # 	ldh a, [hProduct + 3]

        self.A = (self.A - LOW(MAX_STAT_VALUE)) & 0xFF
        # 	ldh a, [hProduct + 2]

        # 	sbc HIGH(MAX_STAT_VALUE)

        # Jump to c, UpdateStat
        self.A = HIGH(MAX_STAT_VALUE)
        # 	ldh [hMultiplicand + 1], a

        self.A = LOW(MAX_STAT_VALUE)
        # 	ldh [hMultiplicand + 2], a

        # 

        # LABEL: UpdateStat
        # 	ldh a, [hProduct + 2]

        # 	ld [hli], a

        # 	ldh a, [hProduct + 3]

        # 	ld [hl], a

        # Stack operation: pop hl
        # LABEL: UpdateStatDone
        self.B = self.C
        self.B = (self.B + 1) & 0xFF
        # self.PrintStatText()
        self.HL = wPlayerBattleStatus2
        self.DE = wPlayerMoveNum
        self.BC = wPlayerMonMinimized
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        self.HL = wEnemyBattleStatus2
        self.DE = wEnemyMoveNum
        self.BC = wEnemyMonMinimized
        # .playerTurn

        self.A = [de]
        # Compare A with MINIMIZE
        # Jump to nz, .notMinimize
        #  ; if a substitute is up, slide off the substitute and show the mon pic before

        #  ; playing the minimize animation

        # 	bit HAS_SUBSTITUTE_UP, [hl]

        # Stack operation: push af
        # Stack operation: push bc
        self.HL = HideSubstituteShowMonAnim
        self.B = BANK(HideSubstituteShowMonAnim)
        # Stack operation: push de
        # self.nz, Bankswitch()
        # Stack operation: pop de
        # .notMinimize

        # self.PlayCurrentMoveAnimation()
        self.A = [de]
        # Compare A with MINIMIZE
        # Jump to nz, .applyBadgeBoostsAndStatusPenalties
        # Stack operation: pop bc
        self.A = 0x1
        # 	ld [bc], a

        self.HL = ReshowSubstituteAnim
        self.B = BANK(ReshowSubstituteAnim)
        # Stack operation: pop af
        # self.nz, Bankswitch()
        # .applyBadgeBoostsAndStatusPenalties

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # self.z, ApplyBadgeStatBoosts()  #  whenever the player uses a stat-up move, badge boosts get reapplied again to every stat,
        # 	                             ; even to those not affected by the stat-up move (will be boosted further)

        self.HL = MonsStatsRoseText
        # self.PrintText()
        # 

        # ; these shouldn't be here

        # self.QuarterSpeedDueToParalysis()  #  apply speed penalty to the player whose turn is not, if it's paralyzed
        # Jump to HalveAttackDueToBurn  #  apply attack penalty to the player whose turn is not, if it's burned
        # 

        # LABEL: RestoreOriginalStatModifier
        # Stack operation: pop hl
        # 	dec [hl]

        # 

        # LABEL: PrintNothingHappenedText
        self.HL = NothingHappenedText
        # Jump to PrintText
        # 

        # LABEL: MonsStatsRoseText
        # 	text_far _MonsStatsRoseText

        # 	text_asm

        self.HL = GreatlyRoseText
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerMoveEffect]
        # Jump to z, .playerTurn
        self.A = [wEnemyMoveEffect]
        # .playerTurn

        # Compare A with ATTACK_DOWN1_EFFECT
        # 	ret nc

        self.HL = RoseText
        return
        # 

        # LABEL: GreatlyRoseText
        # 	text_pause

        # 	text_far _GreatlyRoseText

        # ; fallthrough

        # LABEL: RoseText
        # 	text_far _RoseText

        # 	text_end

        # 

        # LABEL: StatModifierDownEffect
        self.HL = wEnemyMonStatMods
        self.DE = wPlayerMoveEffect
        self.BC = wEnemyBattleStatus1
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .statModifierDownEffect
        self.HL = wPlayerMonStatMods
        self.DE = wEnemyMoveEffect
        self.BC = wPlayerBattleStatus1
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to z, .statModifierDownEffect
        # self.BattleRandom()
        # Compare A with 25 percent + 1  #  chance to miss by in regular battle
        # Jump to c, MoveMissed
        # .statModifierDownEffect

        # self.CheckTargetSubstitute()  #  can't hit through substitute
        # Jump to nz, MoveMissed
        self.A = [de]
        # Compare A with ATTACK_DOWN_SIDE_EFFECT
        # Jump to c, .nonSideEffect
        # self.BattleRandom()
        # Compare A with 33 percent + 1  #  chance for side effects
        # Jump to nc, CantLowerAnymore
        self.A = [de]
        self.A = (self.A - ATTACK_DOWN_SIDE_EFFECT) & 0xFF  #  map each stat to 0-3
        # Jump to .decrementStatMod
        # .nonSideEffect ; non-side effects only

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # self.MoveHitTest()  #  apply accuracy tests
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to nz, MoveMissed
        self.A = [bc]
        # 	bit INVULNERABLE, a ; fly/dig

        # Jump to nz, MoveMissed
        self.A = [de]
        self.A = (self.A - ATTACK_DOWN1_EFFECT) & 0xFF
        # Compare A with EVASION_DOWN1_EFFECT + $3 - ATTACK_DOWN1_EFFECT  #  covers all -1 effects
        # Jump to c, .decrementStatMod
        self.A = (self.A - ATTACK_DOWN2_EFFECT - ATTACK_DOWN1_EFFECT) & 0xFF  #  map -2 effects to corresponding -1 effect
        # .decrementStatMod

        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.B = [hl]
        self.B = (self.B - 1) & 0xFF  #  dec corresponding stat mod
        # Jump to z, CantLowerAnymore  #  if stat mod is 1 (-6), can't lower anymore
        self.A = [de]
        # Compare A with ATTACK_DOWN2_EFFECT - $16  #  $24
        # Jump to c, .ok
        # Compare A with EVASION_DOWN2_EFFECT + $5  #  $44
        # Jump to nc, .ok
        self.B = (self.B - 1) & 0xFF  #  stat down 2 effects only (dec mod again)
        # Jump to nz, .ok
        self.B = (self.B + 1) & 0xFF  #  increment mod to 1 (-6) if it would become 0 (-7)
        # .ok

        # 	ld [hl], b ; save modified mod

        self.A = self.C
        # Compare A with $4
        # Jump to nc, UpdateLoweredStatDone  #  jump for evasion/accuracy
        # Stack operation: push hl
        # Stack operation: push de
        self.HL = wEnemyMonAttack + 1
        self.DE = wEnemyMonUnmodifiedAttack
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .pointToStat
        self.HL = wBattleMonAttack + 1
        self.DE = wPlayerMonUnmodifiedAttack
        # .pointToStat

        # Stack operation: push bc
        # 	sla c

        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF  #  hl = modified stat
        self.A = self.C
        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF  #  de = unmodified stat
        # .noCarry

        # Stack operation: pop bc
        self.A = [hld]
        self.A = (self.A - $1) & 0xFF  #  can't lower stat below 1 (-6)
        # Jump to nz, .recalculateStat
        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, CantLowerAnymore_Pop
        # .recalculateStat

        # ; recalculate affected stat

        # ; paralysis and burn penalties, as well as badge boosts are ignored

        # Stack operation: push hl
        # Stack operation: push bc
        self.HL = StatModifierRatios
        self.B = (self.B - 1) & 0xFF
        # 	sla b

        self.C = self.B
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.A = 0
        # 	ldh [hMultiplicand], a

        self.A = [de]
        # 	ldh [hMultiplicand + 1], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ldh [hMultiplicand + 2], a

        self.A = [hli]
        # 	ldh [hMultiplier], a

        # self.Multiply()
        self.A = [hl]
        # 	ldh [hDivisor], a

        self.B = 0x4
        # self.Divide()
        # Stack operation: pop hl
        # 	ldh a, [hProduct + 3]

        self.B = self.A
        # 	ldh a, [hProduct + 2]

        self.A = self.A | self.B
        # Jump to nz, UpdateLoweredStat
        # 	ldh [hMultiplicand + 1], a

        self.A = 0x1
        # 	ldh [hMultiplicand + 2], a

        # 

        # LABEL: UpdateLoweredStat
        # 	ldh a, [hProduct + 2]

        # 	ld [hli], a

        # 	ldh a, [hProduct + 3]

        # 	ld [hl], a

        # Stack operation: pop de
        # Stack operation: pop hl
        # LABEL: UpdateLoweredStatDone
        self.B = self.C
        self.B = (self.B + 1) & 0xFF
        # Stack operation: push de
        # self.PrintStatText()
        # Stack operation: pop de
        self.A = [de]
        # Compare A with ATTACK_DOWN_SIDE_EFFECT  #  for all side effects, move animation has already played, skip it
        # Jump to nc, .ApplyBadgeBoostsAndStatusPenalties
        # self.PlayCurrentMoveAnimation2()
        # .ApplyBadgeBoostsAndStatusPenalties

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # self.nz, ApplyBadgeStatBoosts()  #  whenever the player uses a stat-down move, badge boosts get reapplied again to every stat,
        # 	                              ; even to those not affected by the stat-down move (will be boosted further)

        self.HL = MonsStatsFellText
        # self.PrintText()
        # 

        # ; These where probably added given that a stat-down move affecting speed or attack will override

        # ; the stat penalties from paralysis and burn respectively.

        # ; But they are always called regardless of the stat affected by the stat-down move.

        # self.QuarterSpeedDueToParalysis()
        # Jump to HalveAttackDueToBurn
        # 

        # LABEL: CantLowerAnymore_Pop
        # Stack operation: pop de
        # Stack operation: pop hl
        # 	inc [hl]

        # 

        # LABEL: CantLowerAnymore
        self.A = [de]
        # Compare A with ATTACK_DOWN_SIDE_EFFECT
        # 	ret nc

        self.HL = NothingHappenedText
        # Jump to PrintText
        # 

        # LABEL: MoveMissed
        self.A = [de]
        # Compare A with $44
        # 	ret nc

        # Jump to ConditionalPrintButItFailed
        # 

        # LABEL: MonsStatsFellText
        # 	text_far _MonsStatsFellText

        # 	text_asm

        self.HL = FellText
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerMoveEffect]
        # Jump to z, .playerTurn
        self.A = [wEnemyMoveEffect]
        # .playerTurn

        # ; check if the move's effect decreases a stat by 2

        # Compare A with BIDE_EFFECT
        # 	ret c

        # Compare A with ATTACK_DOWN_SIDE_EFFECT
        # 	ret nc

        self.HL = GreatlyFellText
        return
        # 

        # LABEL: GreatlyFellText
        # 	text_pause

        # 	text_far _GreatlyFellText

        # ; fallthrough

        # LABEL: FellText
        # 	text_far _FellText

        # 	text_end

        # 

        # LABEL: PrintStatText
        self.HL = StatModTextStrings
        self.C = "@"
        # .findStatName_outer

        self.B = (self.B - 1) & 0xFF
        # Jump to z, .foundStatName
        # .findStatName_inner

        self.A = [hli]
        # Compare A with c
        # Jump to z, .findStatName_outer
        # Jump to .findStatName_inner
        # .foundStatName

        self.DE = wStringBuffer
        self.BC = 0xa
        # Jump to CopyData
        # 

        # INCLUDE "data/battle/stat_mod_names.asm"

        # 

        # INCLUDE "data/battle/stat_modifiers.asm"

        # 

        # LABEL: BideEffect
        self.HL = wPlayerBattleStatus1
        self.DE = wPlayerBideAccumulatedDamage
        self.BC = wPlayerNumAttacksLeft
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .bideEffect
        self.HL = wEnemyBattleStatus1
        self.DE = wEnemyBideAccumulatedDamage
        self.BC = wEnemyNumAttacksLeft
        # .bideEffect

        # 	set STORING_ENERGY, [hl] ; mon is now using bide

        self.A = 0
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        # 	ld [wPlayerMoveEffect], a

        # 	ld [wEnemyMoveEffect], a

        # self.BattleRandom()
        self.A = self.A & $1
        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # 	ld [bc], a ; set Bide counter to 2 or 3 at random

        # 	ldh a, [hWhoseTurn]

        # 	add XSTATITEM_ANIM

        # Jump to PlayBattleAnimation2
        # 

        # LABEL: ThrashPetalDanceEffect
        self.HL = wPlayerBattleStatus1
        self.DE = wPlayerNumAttacksLeft
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .thrashPetalDanceEffect
        self.HL = wEnemyBattleStatus1
        self.DE = wEnemyNumAttacksLeft
        # .thrashPetalDanceEffect

        # 	set THRASHING_ABOUT, [hl] ; mon is now using thrash/petal dance

        # self.BattleRandom()
        self.A = self.A & $1
        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # 	ld [de], a ; set thrash/petal dance counter to 2 or 3 at random

        # 	ldh a, [hWhoseTurn]

        # 	add SHRINKING_SQUARE_ANIM

        # Jump to PlayBattleAnimation2
        # 

        # LABEL: SwitchAndTeleportEffect
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to nz, .handleEnemy
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .notWildBattle1
        self.A = [wCurEnemyLevel]
        self.B = self.A
        self.A = [wBattleMonLevel]
        # Compare A with b  #  is the player's level greater than the enemy's level?
        # Jump to nc, .playerMoveWasSuccessful  #  if so, teleport will always succeed
        # 	add b

        self.C = self.A
        self.C = (self.C + 1) & 0xFF  #  c = playerLevel + enemyLevel + 1
        # .rejectionSampleLoop1

        # self.BattleRandom()
        # Compare A with c  #  get a random number between 0 and c
        # Jump to nc, .rejectionSampleLoop1
        # 	srl b

        # 	srl b  ; b = enemyLevel / 4

        # Compare A with b  #  is rand[0, playerLevel + enemyLevel] >= (enemyLevel / 4)?
        # Jump to nc, .playerMoveWasSuccessful  #  if so, allow teleporting
        self.C = 50
        # self.DelayFrames()
        self.A = [wPlayerMoveNum]
        # Compare A with TELEPORT
        # Jump to nz, PrintDidntAffectText
        # Jump to PrintButItFailedText_
        # .playerMoveWasSuccessful

        # self.ReadPlayerMonCurHPAndStatus()
        self.A = 0
        # 	ld [wAnimationType], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wEscapedFromBattle], a

        self.A = [wPlayerMoveNum]
        # Jump to .playAnimAndPrintText
        # .notWildBattle1

        self.C = 50
        # self.DelayFrames()
        self.HL = IsUnaffectedText
        self.A = [wPlayerMoveNum]
        # Compare A with TELEPORT
        # Jump to nz, PrintText
        # Jump to PrintButItFailedText_
        # .handleEnemy

        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .notWildBattle2
        self.A = [wBattleMonLevel]
        self.B = self.A
        self.A = [wCurEnemyLevel]
        # Compare A with b
        # Jump to nc, .enemyMoveWasSuccessful
        # 	add b

        self.C = self.A
        self.C = (self.C + 1) & 0xFF
        # .rejectionSampleLoop2

        # self.BattleRandom()
        # Compare A with c
        # Jump to nc, .rejectionSampleLoop2
        # 	srl b

        # 	srl b

        # Compare A with b
        # Jump to nc, .enemyMoveWasSuccessful
        self.C = 50
        # self.DelayFrames()
        self.A = [wEnemyMoveNum]
        # Compare A with TELEPORT
        # Jump to nz, PrintDidntAffectText
        # Jump to PrintButItFailedText_
        # .enemyMoveWasSuccessful

        # self.ReadPlayerMonCurHPAndStatus()
        self.A = 0
        # 	ld [wAnimationType], a

        self.A = (self.A + 1) & 0xFF
        # 	ld [wEscapedFromBattle], a

        self.A = [wEnemyMoveNum]
        # Jump to .playAnimAndPrintText
        # .notWildBattle2

        self.C = 50
        # self.DelayFrames()
        self.HL = IsUnaffectedText
        self.A = [wEnemyMoveNum]
        # Compare A with TELEPORT
        # Jump to nz, PrintText
        # Jump to ConditionalPrintButItFailed
        # .playAnimAndPrintText

        # Stack operation: push af
        # self.PlayBattleAnimation()
        self.C = 20
        # self.DelayFrames()
        # Stack operation: pop af
        self.HL = RanFromBattleText
        # Compare A with TELEPORT
        # Jump to z, .printText
        self.HL = RanAwayScaredText
        # Compare A with ROAR
        # Jump to z, .printText
        self.HL = WasBlownAwayText
        # .printText

        # Jump to PrintText
        # 

        # LABEL: RanFromBattleText
        # 	text_far _RanFromBattleText

        # 	text_end

        # 

        # LABEL: RanAwayScaredText
        # 	text_far _RanAwayScaredText

        # 	text_end

        # 

        # LABEL: WasBlownAwayText
        # 	text_far _WasBlownAwayText

        # 	text_end

        # 

        # LABEL: TwoToFiveAttacksEffect
        self.HL = wPlayerBattleStatus1
        self.DE = wPlayerNumAttacksLeft
        self.BC = wPlayerNumHits
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .twoToFiveAttacksEffect
        self.HL = wEnemyBattleStatus1
        self.DE = wEnemyNumAttacksLeft
        self.BC = wEnemyNumHits
        # .twoToFiveAttacksEffect

        # 	bit ATTACKING_MULTIPLE_TIMES, [hl] ; is mon attacking multiple times?

        # 	ret nz

        # 	set ATTACKING_MULTIPLE_TIMES, [hl] ; mon is now attacking multiple times

        self.HL = wPlayerMoveEffect
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .setNumberOfHits
        self.HL = wEnemyMoveEffect
        # .setNumberOfHits

        self.A = [hl]
        # Compare A with TWINEEDLE_EFFECT
        # Jump to z, .twineedle
        # Compare A with ATTACK_TWICE_EFFECT
        self.A = 0x2  #  number of hits it's always 2 for ATTACK_TWICE_EFFECT
        # Jump to z, .saveNumberOfHits
        # ; for TWO_TO_FIVE_ATTACKS_EFFECT 3/8 chance for 2 and 3 hits, and 1/8 chance for 4 and 5 hits

        # self.BattleRandom()
        self.A = self.A & $3
        # Compare A with $2
        # Jump to c, .gotNumHits
        # ; if the number of hits was greater than 2, re-roll again for a lower chance

        # self.BattleRandom()
        self.A = self.A & $3
        # .gotNumHits

        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # .saveNumberOfHits

        # 	ld [de], a

        # 	ld [bc], a

        return
        # .twineedle

        self.A = POISON_SIDE_EFFECT1
        # 	ld [hl], a ; set Twineedle's effect to poison effect

        # Jump to .saveNumberOfHits
        # 

        # LABEL: FlinchSideEffect
        # self.CheckTargetSubstitute()
        # 	ret nz

        self.HL = wEnemyBattleStatus1
        self.DE = wPlayerMoveEffect
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .flinchSideEffect
        self.HL = wPlayerBattleStatus1
        self.DE = wEnemyMoveEffect
        # .flinchSideEffect

        self.A = [de]
        # Compare A with FLINCH_SIDE_EFFECT1
        self.B = 10 percent + 1  #  chance of flinch (FLINCH_SIDE_EFFECT1)
        # Jump to z, .gotEffectChance
        self.B = 30 percent + 1  #  chance of flinch otherwise
        # .gotEffectChance

        # self.BattleRandom()
        # Compare A with b
        # 	ret nc

        # 	set FLINCHED, [hl] ; set mon's status to flinching

        # self.ClearHyperBeam()
        return
        # 

        # LABEL: OneHitKOEffect
        # 	jpfar OneHitKOEffect_

        # 

        # LABEL: ChargeEffect
        self.HL = wPlayerBattleStatus1
        self.DE = wPlayerMoveEffect
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.B = XSTATITEM_ANIM
        # Jump to z, .chargeEffect
        self.HL = wEnemyBattleStatus1
        self.DE = wEnemyMoveEffect
        self.B = XSTATITEM_DUPLICATE_ANIM
        # .chargeEffect

        # 	set CHARGING_UP, [hl]

        self.A = [de]
        self.DE = (self.DE - 1) & 0xFF  #  de contains enemy or player MOVENUM
        # Compare A with FLY_EFFECT
        # Jump to nz, .notFly
        # 	set INVULNERABLE, [hl] ; mon is now invulnerable to typical attacks (fly/dig)

        self.B = TELEPORT  #  load Teleport's animation
        # .notFly

        self.A = [de]
        # Compare A with DIG
        # Jump to nz, .notDigOrFly
        # 	set INVULNERABLE, [hl] ; mon is now invulnerable to typical attacks (fly/dig)

        self.B = SLIDE_DOWN_ANIM
        # .notDigOrFly

        self.A = 0
        # 	ld [wAnimationType], a

        self.A = self.B
        # self.PlayBattleAnimation()
        self.A = [de]
        # 	ld [wChargeMoveNum], a

        self.HL = ChargeMoveEffectText
        # Jump to PrintText
        # 

        # LABEL: ChargeMoveEffectText
        # 	text_far _ChargeMoveEffectText

        # 	text_asm

        self.A = [wChargeMoveNum]
        # Compare A with RAZOR_WIND
        self.HL = MadeWhirlwindText
        # Jump to z, .gotText
        # Compare A with SOLARBEAM
        self.HL = TookInSunlightText
        # Jump to z, .gotText
        # Compare A with SKULL_BASH
        self.HL = LoweredItsHeadText
        # Jump to z, .gotText
        # Compare A with SKY_ATTACK
        self.HL = SkyAttackGlowingText
        # Jump to z, .gotText
        # Compare A with FLY
        self.HL = FlewUpHighText
        # Jump to z, .gotText
        # Compare A with DIG
        self.HL = DugAHoleText
        # .gotText

        return
        # 

        # LABEL: MadeWhirlwindText
        # 	text_far _MadeWhirlwindText

        # 	text_end

        # 

        # LABEL: TookInSunlightText
        # 	text_far _TookInSunlightText

        # 	text_end

        # 

        # LABEL: LoweredItsHeadText
        # 	text_far _LoweredItsHeadText

        # 	text_end

        # 

        # LABEL: SkyAttackGlowingText
        # 	text_far _SkyAttackGlowingText

        # 	text_end

        # 

        # LABEL: FlewUpHighText
        # 	text_far _FlewUpHighText

        # 	text_end

        # 

        # LABEL: DugAHoleText
        # 	text_far _DugAHoleText

        # 	text_end

        # 

        # LABEL: TrappingEffect
        self.HL = wPlayerBattleStatus1
        self.DE = wPlayerNumAttacksLeft
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .trappingEffect
        self.HL = wEnemyBattleStatus1
        self.DE = wEnemyNumAttacksLeft
        # .trappingEffect

        # 	bit USING_TRAPPING_MOVE, [hl]

        # 	ret nz

        # self.ClearHyperBeam()  #  since this effect is called before testing whether the move will hit,
        #                         ; the target won't need to recharge even if the trapping move missed

        # 	set USING_TRAPPING_MOVE, [hl] ; mon is now using a trapping move

        # self.BattleRandom()  #  3/8 chance for 2 and 3 attacks, and 1/8 chance for 4 and 5 attacks
        self.A = self.A & $3
        # Compare A with $2
        # Jump to c, .setTrappingCounter
        # self.BattleRandom()
        self.A = self.A & $3
        # .setTrappingCounter

        self.A = (self.A + 1) & 0xFF
        # 	ld [de], a

        return
        # 

        # LABEL: MistEffect
        # 	jpfar MistEffect_

        # 

        # LABEL: FocusEnergyEffect
        # 	jpfar FocusEnergyEffect_

        # 

        # LABEL: RecoilEffect
        # 	jpfar RecoilEffect_

        # 

        # LABEL: ConfusionSideEffect
        # self.BattleRandom()
        # Compare A with 10 percent  #  chance of confusion
        # 	ret nc

        # Jump to ConfusionSideEffectSuccess
        # 

        # LABEL: ConfusionEffect
        # self.CheckTargetSubstitute()
        # Jump to nz, ConfusionEffectFailed
        # self.MoveHitTest()
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to nz, ConfusionEffectFailed
        # 

        # LABEL: ConfusionSideEffectSuccess
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.HL = wEnemyBattleStatus1
        self.BC = wEnemyConfusedCounter
        self.A = [wPlayerMoveEffect]
        # Jump to z, .confuseTarget
        self.HL = wPlayerBattleStatus1
        self.BC = wPlayerConfusedCounter
        self.A = [wEnemyMoveEffect]
        # .confuseTarget

        # 	bit CONFUSED, [hl] ; is mon confused?

        # Jump to nz, ConfusionEffectFailed
        # 	set CONFUSED, [hl] ; mon is now confused

        # Stack operation: push af
        # self.BattleRandom()
        self.A = self.A & $3
        self.A = (self.A + 1) & 0xFF
        self.A = (self.A + 1) & 0xFF
        # 	ld [bc], a ; confusion status will last 2-5 turns

        # Stack operation: pop af
        # Compare A with CONFUSION_SIDE_EFFECT
        # self.nz, PlayCurrentMoveAnimation2()
        self.HL = BecameConfusedText
        # Jump to PrintText
        # 

        # LABEL: BecameConfusedText
        # 	text_far _BecameConfusedText

        # 	text_end

        # 

        # LABEL: ConfusionEffectFailed
        # Compare A with CONFUSION_SIDE_EFFECT
        # 	ret z

        self.C = 50
        # self.DelayFrames()
        # Jump to ConditionalPrintButItFailed
        # 

        # LABEL: ParalyzeEffect
        # 	jpfar ParalyzeEffect_

        # 

        # LABEL: SubstituteEffect
        # 	jpfar SubstituteEffect_

        # 

        # LABEL: HyperBeamEffect
        self.HL = wPlayerBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .hyperBeamEffect
        self.HL = wEnemyBattleStatus2
        # .hyperBeamEffect

        # 	set NEEDS_TO_RECHARGE, [hl] ; mon now needs to recharge

        return
        # 

        # LABEL: ClearHyperBeam
        # Stack operation: push hl
        self.HL = wEnemyBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .playerTurn
        self.HL = wPlayerBattleStatus2
        # .playerTurn

        # 	res NEEDS_TO_RECHARGE, [hl] ; mon no longer needs to recharge

        # Stack operation: pop hl
        return
        # 

        # LABEL: RageEffect
        self.HL = wPlayerBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .player
        self.HL = wEnemyBattleStatus2
        # .player

        # 	set USING_RAGE, [hl] ; mon is now in "rage" mode

        return
        # 

        # LABEL: MimicEffect
        self.C = 50
        # self.DelayFrames()
        # self.MoveHitTest()
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to nz, .mimicMissed
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.HL = wBattleMonMoves
        self.A = [wPlayerBattleStatus1]
        # Jump to nz, .enemyTurn
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Jump to nz, .letPlayerChooseMove
        self.HL = wEnemyMonMoves
        self.A = [wEnemyBattleStatus1]
        # .enemyTurn

        # 	bit INVULNERABLE, a

        # Jump to nz, .mimicMissed
        # .getRandomMove

        # Stack operation: push hl
        # self.BattleRandom()
        self.A = self.A & $3
        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Stack operation: pop hl
        self.A = self.A & self.A
        # Jump to z, .getRandomMove
        self.D = self.A
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.HL = wBattleMonMoves
        self.A = [wPlayerMoveListIndex]
        # Jump to z, .playerTurn
        self.HL = wEnemyMonMoves
        self.A = [wEnemyMoveListIndex]
        # Jump to .playerTurn
        # .letPlayerChooseMove

        self.A = [wEnemyBattleStatus1]
        # 	bit INVULNERABLE, a

        # Jump to nz, .mimicMissed
        self.A = [wCurrentMenuItem]
        # Stack operation: push af
        self.A = 0x1
        # 	ld [wMoveMenuType], a

        # self.MoveSelectionMenu()
        # self.LoadScreenTilesFromBuffer1()
        self.HL = wEnemyMonMoves
        self.A = [wCurrentMenuItem]
        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.D = [hl]
        # Stack operation: pop af
        self.HL = wBattleMonMoves
        # .playerTurn

        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = self.D
        # 	ld [hl], a

        # 	ld [wNamedObjectIndex], a

        # self.GetMoveName()
        # self.PlayCurrentMoveAnimation()
        self.HL = MimicLearnedMoveText
        # Jump to PrintText
        # .mimicMissed

        # Jump to PrintButItFailedText_
        # 

        # LABEL: MimicLearnedMoveText
        # 	text_far _MimicLearnedMoveText

        # 	text_end

        # 

        # LABEL: LeechSeedEffect
        # 	jpfar LeechSeedEffect_

        # 

        # LABEL: SplashEffect
        # self.PlayCurrentMoveAnimation()
        # Jump to PrintNoEffectText
        # 

        # LABEL: DisableEffect
        # self.MoveHitTest()
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to nz, .moveMissed
        self.DE = wEnemyDisabledMove
        self.HL = wEnemyMonMoves
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .disableEffect
        self.DE = wPlayerDisabledMove
        self.HL = wBattleMonMoves
        # .disableEffect

        # ; no effect if target already has a move disabled

        self.A = [de]
        self.A = self.A & self.A
        # Jump to nz, .moveMissed
        # .pickMoveToDisable

        # Stack operation: push hl
        # self.BattleRandom()
        self.A = self.A & $3
        self.C = self.A
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Stack operation: pop hl
        self.A = self.A & self.A
        # Jump to z, .pickMoveToDisable  #  loop until a non-00 move slot is found
        # 	ld [wNamedObjectIndex], a ; store move number

        # Stack operation: push hl
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.HL = wBattleMonPP
        # Jump to nz, .enemyTurn
        self.A = [wLinkState]
        # Compare A with LINK_STATE_BATTLING
        # Stack operation: pop hl  #  wEnemyMonMoves
        # Jump to nz, .playerTurnNotLinkBattle
        # ; .playerTurnLinkBattle

        # Stack operation: push hl
        self.HL = wEnemyMonPP
        # .enemyTurn

        # Stack operation: push hl
        self.A = [hli]
        self.A = self.A | [HL]
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.A | [HL]
        self.HL = (self.HL + 1) & 0xFF
        self.A = self.A | [HL]
        self.A = self.A & PP_MASK
        # Stack operation: pop hl  #  wBattleMonPP or wEnemyMonPP
        # Jump to z, .moveMissedPopHL  #  nothing to do if all moves have no PP left
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]
        # Stack operation: pop hl
        self.A = self.A & self.A
        # Jump to z, .pickMoveToDisable  #  pick another move if this one had 0 PP
        # .playerTurnNotLinkBattle

        # ; non-link battle enemies have unlimited PP so the previous checks aren't needed

        # self.BattleRandom()
        self.A = self.A & $7
        self.A = (self.A + 1) & 0xFF  #  1-8 turns disabled
        self.C = (self.C + 1) & 0xFF  #  move 1-4 will be disabled
        # 	swap c

        # 	add c ; map disabled move to high nibble of wEnemyDisabledMove / wPlayerDisabledMove

        # 	ld [de], a

        # self.PlayCurrentMoveAnimation2()
        self.HL = wPlayerDisabledMoveNumber
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to nz, .printDisableText
        self.HL = (self.HL + 1) & 0xFF  #  wEnemyDisabledMoveNumber
        # .printDisableText

        self.A = [wNamedObjectIndex]  #  move number
        # 	ld [hl], a

        # self.GetMoveName()
        self.HL = MoveWasDisabledText
        # Jump to PrintText
        # .moveMissedPopHL

        # Stack operation: pop hl
        # .moveMissed

        # Jump to PrintButItFailedText_
        # 

        # LABEL: MoveWasDisabledText
        # 	text_far _MoveWasDisabledText

        # 	text_end

        # 

        # LABEL: PayDayEffect
        # 	jpfar PayDayEffect_

        # 

        # LABEL: ConversionEffect
        # 	jpfar ConversionEffect_

        # 

        # LABEL: HazeEffect
        # 	jpfar HazeEffect_

        # 

        # LABEL: HealEffect
        # 	jpfar HealEffect_

        # 

        # LABEL: TransformEffect
        # 	jpfar TransformEffect_

        # 

        # LABEL: ReflectLightScreenEffect
        # 	jpfar ReflectLightScreenEffect_

        # 

        # LABEL: NothingHappenedText
        # 	text_far _NothingHappenedText

        # 	text_end

        # 

        # LABEL: PrintNoEffectText
        self.HL = NoEffectText
        # Jump to PrintText
        # 

        # LABEL: NoEffectText
        # 	text_far _NoEffectText

        # 	text_end

        # 

        # LABEL: ConditionalPrintButItFailed
        self.A = [wMoveDidntMiss]
        self.A = self.A & self.A
        # 	ret nz ; return if the side effect failed, yet the attack was successful

        # 

        # LABEL: PrintButItFailedText_
        self.HL = ButItFailedText
        # Jump to PrintText
        # 

        # LABEL: ButItFailedText
        # 	text_far _ButItFailedText

        # 	text_end

        # 

        # LABEL: PrintDidntAffectText
        self.HL = DidntAffectText
        # Jump to PrintText
        # 

        # LABEL: DidntAffectText
        # 	text_far _DidntAffectText

        # 	text_end

        # 

        # LABEL: IsUnaffectedText
        # 	text_far _IsUnaffectedText

        # 	text_end

        # 

        # LABEL: PrintMayNotAttackText
        self.HL = ParalyzedMayNotAttackText
        # Jump to PrintText
        # 

        # LABEL: ParalyzedMayNotAttackText
        # 	text_far _ParalyzedMayNotAttackText

        # 	text_end

        # 

        # LABEL: CheckTargetSubstitute
        # Stack operation: push hl
        self.HL = wEnemyBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .next
        self.HL = wPlayerBattleStatus2
        # .next

        # 	bit HAS_SUBSTITUTE_UP, [hl]

        # Stack operation: pop hl
        return
        # 

        # LABEL: PlayCurrentMoveAnimation2
        # ; animation at MOVENUM will be played unless MOVENUM is 0

        # ; plays wAnimationType 3 or 6

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerMoveNum]
        # Jump to z, .notEnemyTurn
        self.A = [wEnemyMoveNum]
        # .notEnemyTurn

        self.A = self.A & self.A
        # 	ret z

        # 

        # LABEL: PlayBattleAnimation2
        # ; play animation ID at a and animation type 6 or 3

        # 	ld [wAnimationID], a

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = ANIMATIONTYPE_SHAKE_SCREEN_HORIZONTALLY_SLOW_2
        # Jump to z, .storeAnimationType
        self.A = ANIMATIONTYPE_SHAKE_SCREEN_HORIZONTALLY_SLOW
        # .storeAnimationType

        # 	ld [wAnimationType], a

        # Jump to PlayBattleAnimationGotID
        # 

        # LABEL: PlayCurrentMoveAnimation
        # ; animation at MOVENUM will be played unless MOVENUM is 0

        # ; resets wAnimationType

        self.A = 0
        # 	ld [wAnimationType], a

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        self.A = [wPlayerMoveNum]
        # Jump to z, .notEnemyTurn
        self.A = [wEnemyMoveNum]
        # .notEnemyTurn

        self.A = self.A & self.A
        # 	ret z

        # 

        # LABEL: PlayBattleAnimation
        # ; play animation ID at a and predefined animation type

        # 	ld [wAnimationID], a

        # 

        # LABEL: PlayBattleAnimationGotID
        # ; play animation at wAnimationID

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	predef MoveAnimation

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return

