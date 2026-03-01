class Z80_constants_battle_anim_constants:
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
        # ; AnimationTypePointerTable indexes (see engine/battle/animations.asm)

        # 	const_def 1

        # 	const ANIMATIONTYPE_SHAKE_SCREEN_VERTICALLY          ; 1

        # 	const ANIMATIONTYPE_SHAKE_SCREEN_HORIZONTALLY_HEAVY  ; 2

        # 	const ANIMATIONTYPE_SHAKE_SCREEN_HORIZONTALLY_SLOW   ; 3

        # 	const ANIMATIONTYPE_BLINK_ENEMY_MON_SPRITE           ; 4

        # 	const ANIMATIONTYPE_SHAKE_SCREEN_HORIZONTALLY_LIGHT  ; 5

        # 	const ANIMATIONTYPE_SHAKE_SCREEN_HORIZONTALLY_SLOW_2 ; 6


