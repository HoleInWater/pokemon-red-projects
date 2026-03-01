class Z80_data_pokemon_base_stats_blastoise:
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
        # 	db DEX_BLASTOISE ; pokedex id

        # 

        # 	db  79,  83, 100,  78,  85

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, WATER ; type

        # 	db 45 ; catch rate

        # 	db 210 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/blastoise.pic", 0, 1 ; sprite dimensions

        # 	dw BlastoisePicFront, BlastoisePicBack

        # 

        # 	db TACKLE, TAIL_WHIP, BUBBLE, WATER_GUN ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     \

        # 	     HYPER_BEAM,   SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         \

        # 	     EARTHQUAKE,   FISSURE,      DIG,          MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         SKULL_BASH,   REST,         SUBSTITUTE,   \

        # 	     SURF,         STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


