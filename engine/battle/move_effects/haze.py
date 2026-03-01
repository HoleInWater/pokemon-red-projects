class Z80_engine_battle_move_effects_haze:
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
        # LABEL: HazeEffect_
        self.A = 0x7
        # ; store 7 on every stat mod

        self.HL = wPlayerMonAttackMod
        # self.ResetStatMods()
        self.HL = wEnemyMonAttackMod
        # self.ResetStatMods()
        # ; copy unmodified stats to battle stats

        self.HL = wPlayerMonUnmodifiedAttack
        self.DE = wBattleMonAttack
        # self.ResetStats()
        self.HL = wEnemyMonUnmodifiedAttack
        self.DE = wEnemyMonAttack
        # self.ResetStats()
        # ; cure non-volatile status, but only for the target

        self.HL = wEnemyMonStatus
        self.DE = wEnemySelectedMove
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .cureStatuses
        self.HL = wBattleMonStatus
        self.DE = (self.DE - 1) & 0xFF  #  wPlayerSelectedMove
        # 

        # .cureStatuses

        self.A = [hl]
        # 	ld [hl], $0

        self.A = self.A & (1 << FRZ) | SLP_MASK
        # Jump to z, .cureVolatileStatuses
        # ; prevent the Pokemon from executing a move if it was asleep or frozen

        self.A = 0xff
        # 	ld [de], a

        # 

        # .cureVolatileStatuses

        self.A = 0
        # 	ld [wPlayerDisabledMove], a

        # 	ld [wEnemyDisabledMove], a

        self.HL = wPlayerDisabledMoveNumber
        # 	ld [hli], a

        # 	ld [hl], a

        self.HL = wPlayerBattleStatus1
        # self.CureVolatileStatuses()
        self.HL = wEnemyBattleStatus1
        # self.CureVolatileStatuses()
        self.HL = PlayCurrentMoveAnimation
        # self.CallBankF()
        self.HL = StatusChangesEliminatedText
        # Jump to PrintText
        # 

        # LABEL: CureVolatileStatuses
        # 	res CONFUSED, [hl]

        self.HL = (self.HL + 1) & 0xFF  #  BATTSTATUS2
        self.A = [hl]
        # 	; clear USING_X_ACCURACY, PROTECTED_BY_MIST, GETTING_PUMPED, and SEEDED statuses

        self.A = self.A & ~((1 << USING_X_ACCURACY) | (1 << PROTECTED_BY_MIST) | (1 << GETTING_PUMPED) | (1 << SEEDED))
        # 	ld [hli], a ; BATTSTATUS3

        self.A = [hl]
        self.A = self.A & %11110000 | (1 << TRANSFORMED)  #  clear Bad Poison, Reflect and Light Screen statuses
        # 	ld [hl], a

        return
        # 

        # LABEL: ResetStatMods
        self.B = 0x8
        # .loop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: ResetStats
        self.B = 0x8
        # .loop

        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: StatusChangesEliminatedText
        # 	text_far _StatusChangesEliminatedText

        # 	text_end


