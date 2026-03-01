class Z80_data_pokemon_base_stats_charizard:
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
        # 	db DEX_CHARIZARD ; pokedex id

        # 

        # 	db  78,  84,  78, 100,  85

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIRE, FLYING ; type

        # 	db 45 ; catch rate

        # 	db 209 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/charizard.pic", 0, 1 ; sprite dimensions

        # 	dw CharizardPicFront, CharizardPicBack

        # 

        # 	db SCRATCH, GROWL, EMBER, LEER ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   SWORDS_DANCE, MEGA_KICK,    TOXIC,        BODY_SLAM,    \

        # 	     TAKE_DOWN,    DOUBLE_EDGE,  HYPER_BEAM,   SUBMISSION,   COUNTER,      \

        # 	     SEISMIC_TOSS, RAGE,         DRAGON_RAGE,  EARTHQUAKE,   FISSURE,      \

        # 	     DIG,          MIMIC,        DOUBLE_TEAM,  REFLECT,      BIDE,         \

        # 	     FIRE_BLAST,   SWIFT,        SKULL_BASH,   REST,         SUBSTITUTE,   \

        # 	     CUT,          STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


