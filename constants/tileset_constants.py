class Z80_constants_tileset_constants:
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
        # ; tileset ids

        # ; Tilesets indexes (see data/tilesets/tileset_headers.asm)

        # 	const_def

        # 	const OVERWORLD    ; 0

        # 	const REDS_HOUSE_1 ; 1

        # 	const MART         ; 2

        # 	const FOREST       ; 3

        # 	const REDS_HOUSE_2 ; 4

        # 	const DOJO         ; 5

        # 	const POKECENTER   ; 6

        # 	const GYM          ; 7

        # 	const HOUSE        ; 8

        # 	const FOREST_GATE  ; 9

        # 	const MUSEUM       ; 10

        # 	const UNDERGROUND  ; 11

        # 	const GATE         ; 12

        # 	const SHIP         ; 13

        # 	const SHIP_PORT    ; 14

        # 	const CEMETERY     ; 15

        # 	const INTERIOR     ; 16

        # 	const CAVERN       ; 17

        # 	const LOBBY        ; 18

        # 	const MANSION      ; 19

        # 	const LAB          ; 20

        # 	const CLUB         ; 21

        # 	const FACILITY     ; 22

        # 	const PLATEAU      ; 23

        # DEF NUM_TILESETS EQU const_value


