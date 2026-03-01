class Z80_engine_battle_move_effects_transform:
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
        # LABEL: TransformEffect_
        self.HL = wBattleMonSpecies
        self.DE = wEnemyMonSpecies
        self.BC = wEnemyBattleStatus3
        self.A = [wEnemyBattleStatus1]
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to nz, .hitTest
        self.HL = wEnemyMonSpecies
        self.DE = wBattleMonSpecies
        self.BC = wPlayerBattleStatus3
        # 	ld [wPlayerMoveListIndex], a

        self.A = [wPlayerBattleStatus1]
        # .hitTest

        # 	bit INVULNERABLE, a ; is mon invulnerable to typical attacks? (fly/dig)

        # Jump to nz, .failed
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.HL = wPlayerBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .transformEffect
        self.HL = wEnemyBattleStatus2
        # .transformEffect

        # ; animation(s) played are different if target has Substitute up

        # 	bit HAS_SUBSTITUTE_UP, [hl]

        # Stack operation: push af
        self.HL = HideSubstituteShowMonAnim
        self.B = BANK(HideSubstituteShowMonAnim)
        # self.nz, Bankswitch()
        self.A = [wOptions]
        # 	add a

        self.HL = PlayCurrentMoveAnimation
        self.B = BANK(PlayCurrentMoveAnimation)
        # Jump to nc, .gotAnimToPlay
        self.HL = AnimationTransformMon
        self.B = BANK(AnimationTransformMon)
        # .gotAnimToPlay

        # self.Bankswitch()
        self.HL = ReshowSubstituteAnim
        self.B = BANK(ReshowSubstituteAnim)
        # Stack operation: pop af
        # self.nz, Bankswitch()
        # Stack operation: pop bc
        self.A = [bc]
        # 	set TRANSFORMED, a ; mon is now transformed

        # 	ld [bc], a

        # Stack operation: pop de
        # Stack operation: pop hl
        # Stack operation: push hl
        # ; transform user into opposing Pokemon

        # ; species

        self.A = [hl]
        # 	ld [de], a

        # ; type 1, type 2, catch rate, and moves

        self.BC = 0x5
        self.HL = (self.HL + BC) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.BC = (self.BC + 1) & 0xFF
        self.BC = (self.BC + 1) & 0xFF
        # self.CopyData()
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .next
        # ; save enemy mon DVs at wTransformedEnemyMonOriginalDVs

        self.A = [de]
        # 	ld [wTransformedEnemyMonOriginalDVs], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ld [wTransformedEnemyMonOriginalDVs + 1], a

        self.DE = (self.DE - 1) & 0xFF
        # .next

        # ; DVs

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # ; Attack, Defense, Speed, and Special stats

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.BC = 0x8
        # self.CopyData()
        self.BC = wBattleMonMoves - wBattleMonPP
        self.HL = (self.HL + BC) & 0xFF  #  ld hl, wBattleMonMoves
        self.B = NUM_MOVES
        # .copyPPLoop

        # ; 5 PP for all moves

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to z, .lessThanFourMoves
        self.A = 0x5
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .copyPPLoop
        # Jump to .copyStats
        # .lessThanFourMoves

        # ; 0 PP for blank moves

        self.A = 0
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .lessThanFourMoves
        # .copyStats

        # ; original (unmodified) stats and stat mods

        # Stack operation: pop hl
        self.A = [hl]
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.HL = wEnemyMonUnmodifiedAttack
        self.DE = wPlayerMonUnmodifiedAttack
        # self..copyBasedOnTurn()  #  original (unmodified) stats
        self.HL = wEnemyMonStatMods
        self.DE = wPlayerMonStatMods
        # self..copyBasedOnTurn()  #  stat mods
        self.HL = TransformedText
        # Jump to PrintText
        # 

        # .copyBasedOnTurn

        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .gotStatsOrModsToCopy
        # Stack operation: push hl
        self.H = self.D
        self.L = self.E
        # Stack operation: pop de
        # .gotStatsOrModsToCopy

        self.BC = 0x8
        # Jump to CopyData
        # 

        # .failed

        self.HL = PrintButItFailedText_
        # Jump to EffectCallBattleCore
        # 

        # LABEL: TransformedText
        # 	text_far _TransformedText

        # 	text_end


