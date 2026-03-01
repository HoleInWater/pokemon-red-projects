class Z80_data_pokemon_base_stats_sandslash:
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
        # 	db DEX_SANDSLASH ; pokedex id

        # 

        # 	db  75, 100, 110,  65,  55

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GROUND, GROUND ; type

        # 	db 90 ; catch rate

        # 	db 163 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/sandslash.pic", 0, 1 ; sprite dimensions

        # 	dw SandslashPicFront, SandslashPicBack

        # 

        # 	db SCRATCH, SAND_ATTACK, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     HYPER_BEAM,   SUBMISSION,   SEISMIC_TOSS, RAGE,         EARTHQUAKE,   \

        # 	     FISSURE,      DIG,          MIMIC,        DOUBLE_TEAM,  BIDE,         \

        # 	     SWIFT,        SKULL_BASH,   REST,         ROCK_SLIDE,   SUBSTITUTE,   \

        # 	     CUT,          STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


