class Z80_data_pokemon_base_stats_wartortle:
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
        # 	db DEX_WARTORTLE ; pokedex id

        # 

        # 	db  59,  63,  80,  58,  65

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, WATER ; type

        # 	db 45 ; catch rate

        # 	db 143 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/wartortle.pic", 0, 1 ; sprite dimensions

        # 	dw WartortlePicFront, WartortlePicBack

        # 

        # 	db TACKLE, TAIL_WHIP, BUBBLE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     \

        # 	     SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         DIG,          \

        # 	     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         SKULL_BASH,   \

        # 	     REST,         SUBSTITUTE,   SURF,         STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


