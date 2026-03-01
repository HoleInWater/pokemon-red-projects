class Z80_data_pokemon_base_stats_slowpoke:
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
        # 	db DEX_SLOWPOKE ; pokedex id

        # 

        # 	db  90,  65,  65,  15,  40

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db WATER, PSYCHIC_TYPE ; type

        # 	db 190 ; catch rate

        # 	db 99 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/slowpoke.pic", 0, 1 ; sprite dimensions

        # 	dw SlowpokePicFront, SlowpokePicBack

        # 

        # 	db CONFUSION, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_FAST ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm TOXIC,        BODY_SLAM,    TAKE_DOWN,    DOUBLE_EDGE,  BUBBLEBEAM,   \

        # 	     WATER_GUN,    ICE_BEAM,     BLIZZARD,     PAY_DAY,      RAGE,         \

        # 	     EARTHQUAKE,   FISSURE,      DIG,          PSYCHIC_M,    TELEPORT,     \

        # 	     MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         FIRE_BLAST,   \

        # 	     SWIFT,        SKULL_BASH,   REST,         THUNDER_WAVE, PSYWAVE,      \

        # 	     TRI_ATTACK,   SUBSTITUTE,   SURF,         STRENGTH,     FLASH

        # 	; end

        # 

        # 	db 0 ; padding


