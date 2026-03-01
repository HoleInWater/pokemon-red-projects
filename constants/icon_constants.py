class Z80_constants_icon_constants:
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
        # ; party menu icons

        # ; used in MonPartySpritePointers (see data/icon_pointers.asm)

        # 	const_def

        # 	const ICON_MON         ; $0

        # 	const ICON_BALL        ; $1

        # 	const ICON_HELIX       ; $2

        # 	const ICON_FAIRY       ; $3

        # 	const ICON_BIRD        ; $4

        # 	const ICON_WATER       ; $5

        # 	const ICON_BUG         ; $6

        # 	const ICON_GRASS       ; $7

        # 	const ICON_SNAKE       ; $8

        # 	const ICON_QUADRUPED   ; $9

        # 	const_skip 4

        # 	const ICON_TRADEBUBBLE ; $e

        # 

        # DEF ICONOFFSET EQU $40 ; difference between alternating icon frames' tile IDs


