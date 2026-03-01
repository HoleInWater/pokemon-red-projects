class Z80_data_pokemon_base_stats_golduck:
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
        # 	db DEX_GOLDUCK ; pokedex id

        # 

        # 	db  80,  82,  78,  85,  80

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, WATER ; type

        # 	db 75 ; catch rate

        # 	db 174 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/golduck.pic", 0, 1 ; sprite dimensions

        # 	dw GolduckPicFront, GolduckPicBack

        # 

        # 	db SCRATCH, TAIL_WHIP, DISABLE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     \

        # 	     HYPER_BEAM,   PAY_DAY,      SUBMISSION,   COUNTER,      SEISMIC_TOSS, \

        # 	     RAGE,         DIG,          MIMIC,        DOUBLE_TEAM,  BIDE,         \

        # 	     SWIFT,        SKULL_BASH,   REST,         SUBSTITUTE,   SURF,         \

        # 	     STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


