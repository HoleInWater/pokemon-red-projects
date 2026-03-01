class Z80_data_pokemon_base_stats_onix:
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
        # 	db DEX_ONIX ; pokedex id

        # 

        # 	db  35,  45, 160,  70,  30

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ROCK, GROUND ; type

        # 	db 45 ; catch rate

        # 	db 108 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/onix.pic", 0, 1 ; sprite dimensions

        # 	dw OnixPicFront, OnixPicBack

        # 

        # 	db TACKLE, SCREECH, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  RAGE,         \

        # 	     EARTHQUAKE,   FISSURE,      DIG,          MIMIC,        DOUBLE_TEAM,  \

        # 	     BIDE,         SELFDESTRUCT, SKULL_BASH,   REST,         EXPLOSION,    \

        # 	     ROCK_SLIDE,   SUBSTITUTE,   STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


