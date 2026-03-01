class Z80_data_pokemon_base_stats_tangela:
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
        # 	db DEX_TANGELA ; pokedex id

        # 

        # 	db  65,  55, 115,  60, 100

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GRASS, GRASS ; type

        # 	db 45 ; catch rate

        # 	db 166 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/tangela.pic", 0, 1 ; sprite dimensions

        # 	dw TangelaPicFront, TangelaPicBack

        # 

        # 	db CONSTRICT, BIND, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     HYPER_BEAM,   RAGE,         MEGA_DRAIN,   SOLARBEAM,    MIMIC,        \

        # 	     DOUBLE_TEAM,  BIDE,         SKULL_BASH,   REST,         SUBSTITUTE,   \

        # 	     CUT

        # 	; end

        # 

        # 	db 0 ; padding


