class Z80_engine_battle_move_effects_paralyze:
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
        # LABEL: ParalyzeEffect_
        self.HL = wEnemyMonStatus
        self.DE = wPlayerMoveType
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .next
        self.HL = wBattleMonStatus
        self.DE = wEnemyMoveType
        # .next

        self.A = [hl]
        self.A = self.A & self.A  #  does the target already have a status ailment?
        # Jump to nz, .didntAffect
        # ; check if the target is immune due to types

        self.A = [de]
        # Compare A with ELECTRIC
        # Jump to nz, .hitTest
        self.B = self.H
        self.C = self.L
        self.BC = (self.BC + 1) & 0xFF
        self.A = [bc]
        # Compare A with GROUND
        # Jump to z, .doesntAffect
        self.BC = (self.BC + 1) & 0xFF
        self.A = [bc]
        # Compare A with GROUND
        # Jump to z, .doesntAffect
        # .hitTest

        # Stack operation: push hl
        # 	callfar MoveHitTest

        # Stack operation: pop hl
        self.A = [wMoveMissed]
        self.A = self.A & self.A
        # Jump to nz, .didntAffect
        # 	set PAR, [hl]

        # 	callfar QuarterSpeedDueToParalysis

        self.C = 30
        # self.DelayFrames()
        # 	callfar PlayCurrentMoveAnimation

        # 	jpfar PrintMayNotAttackText

        # .didntAffect

        self.C = 50
        # self.DelayFrames()
        # 	jpfar PrintDidntAffectText

        # .doesntAffect

        self.C = 50
        # self.DelayFrames()
        # 	jpfar PrintDoesntAffectText


