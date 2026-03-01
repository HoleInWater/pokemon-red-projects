class Z80_constants_type_constants:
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
        # ; TypeNames indexes (see data/types/names.asm)

        # 	const_def

        # 

        # DEF PHYSICAL EQU const_value

        # 	const NORMAL       ; $00

        # 	const FIGHTING     ; $01

        # 	const FLYING       ; $02

        # 	const POISON       ; $03

        # 	const GROUND       ; $04

        # 	const ROCK         ; $05

        # 	const BIRD         ; $06

        # 	const BUG          ; $07

        # 	const GHOST        ; $08

        # 

        # DEF UNUSED_TYPES EQU const_value

        # 	const_next 20

        # DEF UNUSED_TYPES_END EQU const_value

        # 

        # DEF SPECIAL EQU const_value

        # 	const FIRE         ; $14

        # 	const WATER        ; $15

        # 	const GRASS        ; $16

        # 	const ELECTRIC     ; $17

        # 	const PSYCHIC_TYPE ; $18

        # 	const ICE          ; $19

        # 	const DRAGON       ; $1A

        # 

        # DEF NUM_TYPES EQU const_value


