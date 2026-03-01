class Z80_data_pokemon_base_stats_kabutops:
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
        # 	db DEX_KABUTOPS ; pokedex id

        # 

        # 	db  60, 115, 105,  80,  70

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db ROCK, WATER ; type

        # 	db 45 ; catch rate

        # 	db 201 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/kabutops.pic", 0, 1 ; sprite dimensions

        # 	dw KabutopsPicFront, KabutopsPicBack

        # 

        # 	db SCRATCH, HARDEN, ABSORB, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm RAZOR_WIND,   SWORDS_DANCE, MEGA_KICK,    TOXIC,        BODY_SLAM,    \

        # 	     TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     \

        # 	     BLIZZARD,     HYPER_BEAM,   SUBMISSION,   SEISMIC_TOSS, RAGE,         \

        # 	     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         SKULL_BASH,   \

        # 	     REST,         SUBSTITUTE,   SURF

        # 	; end

        # 

        # 	db 0 ; padding


