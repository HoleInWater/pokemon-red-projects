class Z80_constants_oam_constants:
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
        # ; Pseudo-OAM flags used by game logic

        # 	const_def

        # 	const BIT_END_OF_OAM_DATA    ; 0

        # 	const BIT_SPRITE_UNDER_GRASS ; 1

        # 

        # ; Used in SpriteFacingAndAnimationTable (see data/sprites/facings.asm)

        # DEF FACING_END  EQU 1 << BIT_END_OF_OAM_DATA

        # DEF UNDER_GRASS EQU 1 << BIT_SPRITE_UNDER_GRASS


