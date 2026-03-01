class Z80_constants_sprite_data_constants:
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
        # ; sprite facing directions

        # 	const_def 0, $04

        # 	const SPRITE_FACING_DOWN  ; $00

        # 	const SPRITE_FACING_UP    ; $04

        # 	const SPRITE_FACING_LEFT  ; $08

        # 	const SPRITE_FACING_RIGHT ; $0C

        # 

        # 	const_def 0, $40

        # 	const NPC_MOVEMENT_DOWN  ; $00

        # 	const NPC_MOVEMENT_UP    ; $40

        # 	const NPC_MOVEMENT_LEFT  ; $80

        # 	const NPC_MOVEMENT_RIGHT ; $C0

        # 

        # DEF NPC_CHANGE_FACING EQU $E0

        # 

        # ; player direction constants

        # 	const_def

        # 	const PLAYER_DIR_BIT_RIGHT ; 0

        # 	const PLAYER_DIR_BIT_LEFT  ; 1

        # 	const PLAYER_DIR_BIT_DOWN  ; 2

        # 	const PLAYER_DIR_BIT_UP    ; 3

        # 

        # DEF PLAYER_DIR_RIGHT EQU 1 << PLAYER_DIR_BIT_RIGHT

        # DEF PLAYER_DIR_LEFT  EQU 1 << PLAYER_DIR_BIT_LEFT

        # DEF PLAYER_DIR_DOWN  EQU 1 << PLAYER_DIR_BIT_DOWN

        # DEF PLAYER_DIR_UP    EQU 1 << PLAYER_DIR_BIT_UP


