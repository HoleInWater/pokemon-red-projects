class Z80_data_pokemon_base_stats_weepinbell:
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
        # 	db DEX_WEEPINBELL ; pokedex id

        # 

        # 	db  65,  90,  50,  55,  85

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GRASS, POISON ; type

        # 	db 120 ; catch rate

        # 	db 151 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/weepinbell.pic", 0, 1 ; sprite dimensions

        # 	dw WeepinbellPicFront, WeepinbellPicBack

        # 

        # 	db VINE_WHIP, GROWTH, WRAP, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  RAGE,         \

        # 	     MEGA_DRAIN,   SOLARBEAM,    MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         REST,         SUBSTITUTE,   CUT

        # 	; end

        # 

        # 	db 0 ; padding


