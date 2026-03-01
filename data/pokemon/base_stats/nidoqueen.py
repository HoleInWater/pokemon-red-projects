class Z80_data_pokemon_base_stats_nidoqueen:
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
        # 	db DEX_NIDOQUEEN ; pokedex id

        # 

        # 	db  90,  82,  87,  76,  75

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db POISON, GROUND ; type

        # 	db 45 ; catch rate

        # 	db 194 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/nidoqueen.pic", 0, 1 ; sprite dimensions

        # 	dw NidoqueenPicFront, NidoqueenPicBack

        # 

        # 	db TACKLE, SCRATCH, TAIL_WHIP, BODY_SLAM ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        HORN_DRILL,   BODY_SLAM,    \

        # 	     TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     \

        # 	     BLIZZARD,     HYPER_BEAM,   PAY_DAY,      SUBMISSION,   COUNTER,      \

        # 	     SEISMIC_TOSS, RAGE,         THUNDERBOLT,  THUNDER,      EARTHQUAKE,   \

        # 	     FISSURE,      MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     FIRE_BLAST,   SKULL_BASH,   REST,         ROCK_SLIDE,   SUBSTITUTE,   \

        # 	     SURF,         STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


