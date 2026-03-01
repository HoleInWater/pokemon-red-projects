class Z80_data_pokemon_base_stats_bulbasaur:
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
        # 	db DEX_BULBASAUR ; pokedex id

        # 

        # 	db  45,  49,  49,  45,  65

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GRASS, POISON ; type

        # 	db 45 ; catch rate

        # 	db 64 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/bulbasaur.pic", 0, 1 ; sprite dimensions

        # 	dw BulbasaurPicFront, BulbasaurPicBack

        # 

        # 	db TACKLE, GROWL, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     RAGE,         MEGA_DRAIN,   SOLARBEAM,    MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         REST,         SUBSTITUTE,   CUT

        # 	; end

        # 

        # 	db 0 ; padding


