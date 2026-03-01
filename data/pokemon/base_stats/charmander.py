class Z80_data_pokemon_base_stats_charmander:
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
        # 	db DEX_CHARMANDER ; pokedex id

        # 

        # 	db  39,  52,  43,  65,  50

        # 	;   hp  atk  def  spd  spc

        # 

        # 	db FIRE, FIRE ; type

        # 	db 45 ; catch rate

        # 	db 65 ; base exp

        # 

        # 	INCBIN "gfx/pokemon/front/charmander.pic", 0, 1 ; sprite dimensions

        # 	dw CharmanderPicFront, CharmanderPicBack

        # 

        # 	db SCRATCH, GROWL, NO_MOVE, NO_MOVE ; level 1 learnset

        # 	db GROWTH_MEDIUM_SLOW ; growth rate

        # 

        # 	; tm/hm learnset

        # 	tmhm MEGA_PUNCH,   SWORDS_DANCE, MEGA_KICK,    TOXIC,        BODY_SLAM,    \

        # 	     TAKE_DOWN,    DOUBLE_EDGE,  SUBMISSION,   COUNTER,      SEISMIC_TOSS, \

        # 	     RAGE,         DRAGON_RAGE,  DIG,          MIMIC,        DOUBLE_TEAM,  \

        # 	     REFLECT,      BIDE,         FIRE_BLAST,   SWIFT,        SKULL_BASH,   \

        # 	     REST,         SUBSTITUTE,   CUT,          STRENGTH

        # 	; end

        # 

        # 	db 0 ; padding


