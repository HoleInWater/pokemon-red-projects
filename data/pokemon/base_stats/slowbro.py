class Z80_data_pokemon_base_stats_slowbro:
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
        # 	db DEX_SLOWBRO ; pokedex id

        # 

        # 	db  95,  75, 110,  30,  80

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, PSYCHIC_TYPE ; type

        # 	db 75 ; catch rate

        # 	db 164 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/slowbro.pic", 0, 1 ; sprite dimensions

        # 	dw SlowbroPicFront, SlowbroPicBack

        # 

        # 	db CONFUSION, DISABLE, HEADBUTT, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     \

        # 	     HYPER_BEAM,   PAY_DAY,      SUBMISSION,   COUNTER,      SEISMIC_TOSS, \

        # 	     RAGE,         EARTHQUAKE,   FISSURE,      DIG,          PSYCHIC_M,    \

        # 	     TELEPORT,     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     FIRE_BLAST,   SWIFT,        SKULL_BASH,   REST,         THUNDER_WAVE, \

        # 	     PSYWAVE,      TRI_ATTACK,   SUBSTITUTE,   SURF,         STRENGTH,     \

        # 	     FLASH

        # 	; end

        # 

        # 	db 0 ; padding


