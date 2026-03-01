class Z80_engine_battle_move_effects_focus_energy:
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
        # LABEL: FocusEnergyEffect_
        self.HL = wPlayerBattleStatus2
        # 	ldh a, [hWhoseTurn]

        self.A = self.A & self.A
        # Jump to z, .notEnemy
        self.HL = wEnemyBattleStatus2
        # .notEnemy

        # 	bit GETTING_PUMPED, [hl] ; is mon already using focus energy?

        # Jump to nz, .alreadyUsing
        # 	set GETTING_PUMPED, [hl] ; mon is now using focus energy

        # 	callfar PlayCurrentMoveAnimation

        self.HL = GettingPumpedText
        # Jump to PrintText
        # .alreadyUsing

        self.C = 50
        # self.DelayFrames()
        # 	jpfar PrintButItFailedText_

        # 

        # LABEL: GettingPumpedText
        # 	text_pause

        # 	text_far _GettingPumpedText

        # 	text_end


