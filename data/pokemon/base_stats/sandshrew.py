class Z80_data_pokemon_base_stats_sandshrew:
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
        # 	db DEX_SANDSHREW ; pokedex id

        # 

        # 	db  50,  75,  85,  40,  30

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db GROUND, GROUND ; type

        # 	db 255 ; catch rate

        # 	db 93 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/sandshrew.pic", 0, 1 ; sprite dimensions

        # 	dw SandshrewPicFront, SandshrewPicBack

        # 

        # 	db SCRATCH, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm SWORDS_DANCE, TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     SUBMISSION,   SEISMIC_TOSS, RAGE,         EARTHQUAKE,   FISSURE,      \

        # 	     DIG,          MIMIC,        DOUBLE_TEAM,  BIDE,         SWIFT,        \

        # 	     SKULL_BASH,   REST,         ROCK_SLIDE,   SUBSTITUTE,   CUT,          \

        # 	     STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


