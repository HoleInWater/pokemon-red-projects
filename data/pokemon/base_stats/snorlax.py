class Z80_data_pokemon_base_stats_snorlax:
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
        # 	db DEX_SNORLAX ; pokedex id

        # 

        # 	db 160, 110,  65,  30,  65

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db NORMAL, NORMAL ; type

        # 	db 25 ; catch rate

        # 	db 154 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/snorlax.pic", 0, 1 ; sprite dimensions

        # 	dw SnorlaxPicFront, SnorlaxPicBack

        # 

        # 	db HEADBUTT, AMNESIA, REST, NO_MOVE ; level 1 learnset

        # 	db GROWTH_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   MEGA_KICK,    TOXIC,        BODY_SLAM,    TAKE_DOWN,    \

        # 	     DOUBLE_EDGE,  BUBBLEBEAM,   WATER_GUN,    ICE_BEAM,     BLIZZARD,     \

        # 	     HYPER_BEAM,   PAY_DAY,      SUBMISSION,   COUNTER,      SEISMIC_TOSS, \

        # 	     RAGE,         SOLARBEAM,    THUNDERBOLT,  THUNDER,      EARTHQUAKE,   \

        # 	     FISSURE,      PSYCHIC_M,    MIMIC,        DOUBLE_TEAM,  REFLECT,      \

        # 	     BIDE,         METRONOME,    SELFDESTRUCT, FIRE_BLAST,   SKULL_BASH,   \

        # 	     REST,         PSYWAVE,      ROCK_SLIDE,   SUBSTITUTE,   SURF,         \

        # 	     STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


