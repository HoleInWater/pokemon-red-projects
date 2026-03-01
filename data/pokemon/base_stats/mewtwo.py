class Z80_data_pokemon_base_stats_mewtwo:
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
        # 	db DEX_MEWTWO ; pokedex id

        # 

        # 	db 106, 110,  90, 130, 154

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db PSYCHIC_TYPE, PSYCHIC_TYPE ; type

        # 	db 3 ; catch rate

        # 	db 220 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/mewtwo.pic", 0, 1 ; sprite dimensions

        # 	dw MewtwoPicFront, MewtwoPicBack

        # 

        # 	db CONFUSION, DISABLE, SWIFT, PSYCHIC_M ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     \

        # 	     HYPER_BEAM,   PAY_DAY,      SUBMISSION,   COUNTER,      SEISMIC_TOSS, \

        # 	     RAGE,         SOLARBEAM,    THUNDERBOLT,  THUNDER,      PSYCHIC_M,    \

        # 	     TELEPORT,     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     METRONOME,    SELFDESTRUCT, FIRE_BLAST,   SKULL_BASH,   REST,         \

        # 	     THUNDER_WAVE, PSYWAVE,      TRI_ATTACK,   SUBSTITUTE,   STRENGTH,     \

        # 	     FLASH

        # 	; end

        # 

        # 	db 0 ; padding


