class Z80_data_pokemon_base_stats_mew:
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
        # 	db DEX_MEW ; pokedex id

        # 

        # 	db 100, 100, 100, 100, 100

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db PSYCHIC_TYPE, PSYCHIC_TYPE ; type

        # 	db 45 ; catch rate

        # 	db 64 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/mew.pic", 0, 1 ; sprite dimensions

        # 	dw MewPicFront, MewPicBack

        # 

        # 	db POUND, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   RAZOR_WIND,   SWORDS_DANCE, WHIRLWIND,    MEGA_KICK,    \

        # 	     TOXIC,        HORN_DRILL,   BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  \

        # 	     BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     HYPER_BEAM,   \

        # 	     PAY_DAY,      SUBMISSION,   COUNTER,      SEISMIC_TOSS, RAGE,         \

        # 	     MEGA_DRAIN,   SOLARBEAM,    DRAGON_RAGE,  THUNDERBOLT,  THUNDER,      \

        # 	     EARTHQUAKE,   FISSURE,      DIG,          PSYCHIC_M,    TELEPORT,     \

        # 	     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         METRONOME,    \

        # 	     SELFDESTRUCT, EGG_BOMB,     FIRE_BLAST,   SWIFT,        SKULL_BASH,   \

        # 	     SOFTBOILED,   DREAM_EATER,  SKY_ATTACK,   REST,         THUNDER_WAVE, \

        # 	     PSYWAVE,      EXPLOSION,    ROCK_SLIDE,   TRI_ATTACK,   SUBSTITUTE,   \

        # 	     CUT,          FLY,          SURF,         STRENGTH,     FLASH,        \

        # 	     UNUSED

        # 	; end

        # 

        # 	db %11111111 ; padding


