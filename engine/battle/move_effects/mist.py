class Z80_engine_battle_move_effects_mist:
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
        # LABEL: MistEffect_
        self.HL = wPlayerBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .mistEffect
        self.HL = wEnemyBattleStatus2
        # .mistEffect

        # 	bit PROTECTED_BY_MIST, [hl] ; is mon protected by mist?

        # Jump to nz, .mistAlreadyInUse
        # 	set PROTECTED_BY_MIST, [hl] ; mon is now protected by mist

        # 	callfar PlayCurrentMoveAnimation

        self.HL = ShroudedInMistText
        # Jump to PrintText
        # .mistAlreadyInUse

        # 	jpfar PrintButItFailedText_

        # 

        # LABEL: ShroudedInMistText
        # 	text_far _ShroudedInMistText

        # 	text_end


