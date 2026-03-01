class Z80_data_pokemon_base_stats_shellder:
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
        # 	db DEX_SHELLDER ; pokedex id

        # 

        # 	db  30,  65, 100,  40,  45

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, WATER ; type

        # 	db 190 ; catch rate

        # 	db 97 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/shellder.pic", 0, 1 ; sprite dimensions

        # 	dw ShellderPicFront, ShellderPicBack

        # 

        # 	db TACKLE, WITHDRAW, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    \

        # 	     ICE_BEAM,     BLIZZARD,     RAGE,         TELEPORT,     MIMIC,        \

        # 	     DOUBLE_TEAM,  REFLECT,      BIDE,         SELFDESTRUCT, SWIFT,        \

        # 	     REST,         EXPLOSION,    TRI_ATTACK,   SUBSTITUTE,   SURF

        # 	; end

        # 

        # 	db 0 ; padding


