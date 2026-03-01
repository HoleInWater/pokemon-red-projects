class Z80_data_pokemon_base_stats_omastar:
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
        # 	db DEX_OMASTAR ; pokedex id

        # 

        # 	db  70,  60, 125,  55, 115

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ROCK, WATER ; type

        # 	db 45 ; catch rate

        # 	db 199 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/omastar.pic", 0, 1 ; sprite dimensions

        # 	dw OmastarPicFront, OmastarPicBack

        # 

        # 	db WATER_GUN, WITHDRAW, HORN_ATTACK, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        HORN_DRILL,   BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   \

        # 	     SUBMISSION,   SEISMIC_TOSS, RAGE,         MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         SKULL_BASH,   REST,         SUBSTITUTE,   \

        # 	     SURF

        # 	; end

        # 

        # 	db 0 ; padding


